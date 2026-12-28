import { children, fold, load, parents, person, save } from './book.mjs';

export function mount(doc, host) {
  const $ = id => doc.getElementById(id);
  const node = (tag, text = '', style = '') => {
    const element = doc.createElement(tag);
    element.className = style;
    element.textContent = text;
    return element;
  };
  const button = (label, run, style = '') => {
    const el = node('button', label, style);
    el.type = 'button';
    el.onclick = run;
    return el;
  };

  let storage, book;
  try {
    storage = host.localStorage;
    book = load(storage);
  } catch {
    $('blocked').hidden = false;
    $('retry').onclick = () => host.location.reload();
    return;
  }

  let selected = Number(host.location.hash.slice(1));
  if (!person(book, selected)) selected = book.people[0]?.id;
  let draft = null;
  const dialog = $('editor');
  const get = id => person(book, id);
  const hint = p => p.hint ? 'Dấu hiệu · ' + p.hint : 'Chưa ghi dấu hiệu';
  const label = id => {
    const p = get(id);
    return JSON.stringify(p.name) + (p.hint ? ' · ' + JSON.stringify(p.hint) : ' · chưa ghi dấu hiệu');
  };

  function openProfile(id) {
    discard();
    selected = id;
    $('status').textContent = '';
    render();
    $('title').focus();
  }

  function card(id, active = false) {
    const p = get(id);
    const el = button('', () => openProfile(id), 'person');
    if (active) el.setAttribute('aria-current', 'true');
    el.append(node('strong', p.name), node('small', hint(p)));
    return el;
  }

  function directory() {
    const q = fold($('find').value);
    const matches = book.people.filter(p => fold(p.name).includes(q) || fold(p.hint).includes(q));
    $('count').textContent = book.people.length + ' người';
    $('list').replaceChildren(...matches.map(p => card(p.id, p.id === selected)));
    if (!matches.length) {
      $('list').append(node('p', book.people.length ? 'Không tìm thấy. Thử tên hoặc dấu hiệu khác.' : 'Chưa có hồ sơ.'));
    }
  }

  function branch(id) {
    const el = node('section', '', 'branch');
    const grandparents = node('div', '', 'grandparents');
    const ids = parents(book, id);
    if (!ids.length) grandparents.append(node('p', 'Chưa ghi ông bà qua người này'));
    for (const grand of ids) grandparents.append(card(grand));
    const tools = node('div', '', 'tools');
    tools.append(button('Thay', () => relation('replace',id)), button('Gỡ', () => relation('unlink',id)));
    el.append(node('span','Ông bà','kicker'), grandparents, node('div','↓','arrow'),
      node('span','Phụ huynh','kicker'), card(id), tools, node('div','↓','arrow'));
    return el;
  }

  function render() {
    directory();
    const p = get(selected);
    $('intro').hidden = !!p;
    $('profile').hidden = !p;
    if (!p) return;
    const fragment = '#' + p.id;
    if (host.location.hash !== fragment) host.history.replaceState(null, '', fragment);
    $('title').textContent = p.name;
    $('hint').textContent = hint(p);
    const above = parents(book, selected);
    $('branches').replaceChildren(...above.map(branch));
    if (!above.length) $('branches').append(node('p','Chưa ghi phụ huynh. Nếu thiếu người, hãy thêm hồ sơ trước.'));
    $('current').replaceChildren(node('strong', p.name), node('small', hint(p)));
    const below = children(book, selected);
    $('kids').replaceChildren(...below.map(id => card(id)));
    if (!below.length) $('kids').append(node('p','Chưa ghi con.'));
  }

  function discard() {
    draft = null;
    if (dialog.open) dialog.close();
    $('error').textContent = '';
  }

  function editor(type) {
    $('status').textContent = '';
    const editing = type === 'edit';
    const p = editing ? get(selected) : null;
    draft = { type, id: p?.id };
    $('details').hidden = false;
    $('relation').hidden = true;
    $('action').textContent = editing ? 'Sửa hồ sơ' : 'Thêm người';
    $('name').value = p?.name ?? '';
    $('mark').value = p?.hint ?? '';
    $('submit').disabled = false;
    $('submit').textContent = 'Lưu hồ sơ';
    $('error').textContent = '';
    dialog.showModal();
    $('name').focus();
  }

  function relation(type, old) {
    $('status').textContent = '';
    const addingChild = type === 'linkChild';
    const titles = { link: 'Nối phụ huynh', linkChild: 'Nối con', replace: 'Thay phụ huynh', unlink: 'Gỡ liên kết' };
    draft = { type, old, focus: selected };
    $('action').textContent = titles[type];
    $('details').hidden = true;
    $('relation').hidden = false;
    const ids = addingChild ? children(book, selected) : parents(book, selected);
    $('saved').textContent = 'Đã ghi · ' + (addingChild ? 'Con của ' : 'Phụ huynh của ') +
      label(selected) + ' — ' + (ids.length ? ids.map(label).join(' và ') : 'chưa ghi');
    $('selection').hidden = type === 'unlink';
    $('prompt').textContent = addingChild ? 'Chọn con' : type === 'replace' ? 'Chọn người thay thế' : 'Chọn phụ huynh';
    const options = [node('option', 'Chọn một người…')];
    options[0].value = '';
    for (const p of book.people) {
      const option = node('option', label(p.id));
      option.value = String(p.id);
      options.push(option);
    }
    $('candidate').replaceChildren(...options);
    $('candidate').value = '';
    $('submit').textContent = type === 'unlink' ? 'Xác nhận gỡ' : 'Xác nhận';
    updatePreview();
    dialog.showModal();
  }

  // Cùng một lệnh cho dòng xem trước và lần xác nhận, không giữ lựa chọn sau khi hủy.
  function command() {
    const { type, old, focus } = draft;
    const pick = Number($('candidate').value);
    if (type === 'linkChild') return { type:'link', parent:focus, child:pick };
    return { type, old, child:focus, parent:pick };
  }

  function updatePreview() {
    $('error').textContent = '';
    const { type, old, child, parent } = command();
    $('submit').disabled = type !== 'unlink' && !($('candidate').value);
    let text = '';
    if (type === 'unlink') {
      text = 'Gỡ ' + label(old) + ' → ' + label(child) + '. Vẫn giữ cả hai hồ sơ.';
    } else if ($('submit').disabled) {
      text = book.people.length < 2 ? 'Hủy rồi thêm người thứ hai trước khi nối.' : '';
    } else if (type === 'replace') {
      text = 'Thay ' + label(old) + ' bằng ' + label(parent) + ' cho ' + label(child) + '.';
    } else {
      text = label(parent) + ' → ' + label(child) + ' (phụ huynh → con).';
    }
    $('preview').textContent = text ? 'Dự kiến · ' + text : '';
  }

  $('form').onsubmit = event => {
    event.preventDefault();
    if (!draft || $('submit').disabled) return;
    const profile = ['add', 'edit'].includes(draft.type);
    const action = profile ? { ...draft, name:$('name').value, hint:$('mark').value } : command();
    try {
      book = save(storage, book, action);
    } catch (error) {
      $('error').textContent = error.message;
      return;
    }
    if (action.type === 'add') selected = book.people.at(-1).id;
    if (profile) $('find').value = '';
    discard();
    render();
    $('title').focus();
    $('status').textContent = profile ? 'Đã lưu hồ sơ.' : 'Đã lưu thay đổi quan hệ.';
  };

  $('find').oninput = directory;
  $('start').onclick = $('add').onclick = () => editor('add');
  $('edit').onclick = () => editor('edit');
  $('link').onclick = () => relation('link');
  $('linkChild').onclick = () => relation('linkChild');
  $('candidate').onchange = updatePreview;
  $('cancel').onclick = discard;
  dialog.oncancel = discard;
  $('add').disabled = false;
  render();
  doc.querySelector('main').hidden = false;
}
