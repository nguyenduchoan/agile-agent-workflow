import {change, read, relatives} from './registry.mjs';

const key = 'so-gia-pha.v1';
const $ = id => document.getElementById(id);
const make = (tag, text, className) => {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
};

let raw, book, active, draft;
const person = id => book.people.find(p => p.id === id);
const parents = id => relatives(book, id, 0);
const children = id => relatives(book, id, 1);
const info = p => [p.year || 'Chưa rõ năm', p.note].filter(Boolean).join(' · ');
const label = id => person(id).name + ' · ' + info(person(id));

function reload() {
  $('editor').close();
  $('workspace').hidden = true;
  $('blocked').hidden = true;
  try {
    raw = localStorage.getItem(key);
    book = read(raw);
  } catch {
    book = null;
    $('blocked').hidden = false;
    return;
  }
  $('workspace').hidden = false;
  display(person(active)?.id || book.people[0]?.id);
}

function showEditor(type, parent) {
  const isProfile = type === 'edit' || type === 'add';
  draft = {type, child:active, parent};
  $('form').reset();
  $('error').textContent = '';
  $('heading').textContent = {
    add:'Thêm người', edit:'Sửa hồ sơ', link:'Nối cha mẹ', replace:'Đổi cha mẹ', remove:'Gỡ liên kết'
  }[type];
  $('save').textContent = type === 'remove' ? 'Gỡ liên kết' : 'Lưu';
  $('profile').hidden = !isProfile;
  $('relation').hidden = isProfile;
  if (isProfile) {
    const p = type === 'add' ? {} : person(active);
    for (const field of ['name','year','note']) $(field).value = p[field] || '';
  } else {
    $('target').textContent = 'Người con · ' + label(active);
    $('choice').hidden = type === 'remove';
    $('caption').textContent = type === 'replace' ? 'Chọn người thay' : 'Chọn cha hoặc mẹ';
    $('select').replaceChildren(new Option('Chọn một hồ sơ…', ''));
    for (const p of book.people) $('select').add(new Option(label(p.id), p.id));
    preview();
  }
  $('editor').showModal();
  if (isProfile) $('name').focus();
  else if (type !== 'remove') $('select').focus();
}

function preview() {
  $('error').textContent = '';
  const {type, child, parent} = draft;
  const next = $('select').value;
  const panel = $('preview');
  panel.replaceChildren();
  const line = (title, text) => {
    const row = make('div');
    row.append(make('small', title), make('strong', text));
    panel.append(row);
  };
  if (parent) line(type === 'remove' ? 'Chỉ gỡ mối nối với' : 'Từ', label(parent));
  if (next) line(type === 'link' ? 'Nối với' : 'Sang', label(next));
  const kept = parents(child).filter(id => id !== parent);
  if (kept.length) line('Vẫn giữ cha mẹ', kept.map(label).join(' / '));
  if (type === 'remove') panel.append(make('p','Cả hai hồ sơ vẫn ở trong sổ.'));
}

function save(event) {
  event.preventDefault();
  if (!book || !$('editor').open) return;
  const action = {...draft};
  if (action.type === 'edit' || action.type === 'add') {
    Object.assign(action, {id:active, name:$('name').value, year:$('year').value, note:$('note').value});
  }
  if (action.type === 'link') action.parent = $('select').value;
  if (action.type === 'replace') action.next = $('select').value;
  if (['link','replace'].includes(action.type) && !$('select').value) {
    $('error').textContent = 'Hãy chọn một hồ sơ.';
    return;
  }
  let changed;
  try {
    changed = change(book, action);
  } catch (error) {
    $('error').textContent = 'Chưa lưu. ' + error.message;
    return;
  }

  let current;
  try {
    current = localStorage.getItem(key);
  } catch {
    $('editor').close();
    $('workspace').hidden = true;
    $('blocked').hidden = false;
    book = null;
    return;
  }
  if (current !== raw) {
    $('error').textContent = 'Chưa lưu. Bản trong trình duyệt đã thay đổi. Tải lại trang và kiểm tra cây trước khi sửa.';
    return;
  }
  const serialized = JSON.stringify(changed);
  try {
    localStorage.setItem(key, serialized);
  } catch {
    const preserved = action.parent && action.type !== 'link'
      ? ' Liên kết giữa ' + label(action.child) + ' và ' + label(action.parent) + ' vẫn còn.' : '';
    $('error').textContent = 'Chưa lưu. Không ghi được dữ liệu.' + preserved + ' Kiểm tra nơi lưu rồi thử lại.';
    return;
  }
  book = changed;
  raw = serialized;
  $('editor').close();
  display(action.type === 'add' ? book.people.at(-1).id : active, 'Đã lưu vào trình duyệt.');
}

function identity(id, className) {
  const p = person(id);
  const node = make('button', '', className);
  const initials = make('span', Array.from(p.name)[0].toLocaleUpperCase('vi'), 'avatar');
  initials.setAttribute('aria-hidden', 'true');
  const text = make('span');
  text.append(make('strong', p.name), make('small', info(p)));
  node.append(initials, text);
  node.dataset.id = id;
  if (active === id) node.setAttribute('aria-current', 'true');
  node.onclick = () => {
    display(id);
    if (matchMedia('(max-width: 730px)').matches) $('view').scrollIntoView();
  };
  return node;
}

function roster() {
  const query = $('search').value.trim().normalize().toLocaleLowerCase('vi');
  const people = book.people.filter(p => label(p.id).toLocaleLowerCase('vi').includes(query));
  $('list').replaceChildren(...people.map(p => identity(p.id, 'row')));
  if (!people.length) $('list').append(make('p','Không tìm thấy hồ sơ phù hợp.'));
}

function level(role, title, ids, emptyText, connect) {
  const section = make('section', '', 'level');
  section.id = role;
  if (title) section.append(make('h3', title));
  const group = make('div', '', 'group');
  for (const id of ids) {
    const card = make('div', '', 'card');
    card.append(identity(id, 'node'));
    if (role === 'parents') {
      const actions = make('div', '', 'tools');
      for (const [action, caption] of [['replace','Đổi'],['remove','Gỡ']]) {
        const button = make('button', caption);
        button.setAttribute('aria-label', caption + ' ' + label(id));
        button.onclick = () => showEditor(action, id);
        actions.append(button);
      }
      card.append(actions);
    }
    group.append(card);
  }
  if (!ids.length) group.append(make('p', emptyText, 'empty'));
  if (connect) {
    const link = make('button', '+ Nối cha mẹ', 'outline');
    link.id = 'link';
    link.onclick = () => showEditor('link');
    group.append(link);
  }
  section.append(group);
  $('generations').append(section);
}

function display(id, message = '') {
  active = id;
  $('welcome').hidden = Boolean(id);
  $('book').hidden = !id;
  $('status').textContent = message;
  if (!id) return;
  $('count').textContent = book.people.length;
  $('headline').textContent = label(id);
  $('search').value = '';
  roster();
  $('generations').replaceChildren();
  const direct = parents(id);
  const above = [...new Set(direct.flatMap(parents))];
  if (above.length) level('grandparents', 'Ông bà', above);
  level('parents', 'Cha mẹ', direct, 'Chưa ghi cha mẹ', true);
  level('focus', '', [id]);
  level('children', 'Con', children(id), 'Chưa ghi con');
  $('tree').scrollLeft = 0;
  draw();
}

// Chỉ nối hai nút ở hai hàng liền kề khi có đúng cặp trên bản ghi.
function draw() {
  const svg = $('lines');
  svg.replaceChildren();
  if (!book || !active || $('workspace').hidden) return;
  const box = $('generations').getBoundingClientRect();
  const rows = Array.from($('generations').children, row => [...row.querySelectorAll('.node')]);
  for (let i = 1; i < rows.length; i++) {
    for (const from of rows[i - 1]) {
      const ids = children(from.dataset.id);
      for (const to of rows[i]) {
        if (!ids.includes(to.dataset.id)) continue;
        const a = from.parentElement.getBoundingClientRect(), b = to.parentElement.getBoundingClientRect();
        const x = a.left + a.width/2 - box.left, y = a.bottom - box.top;
        const u = b.left + b.width/2 - box.left, v = b.top - box.top;
        const mid = (y + v)/2;
        const path = document.createElementNS('http://www.w3.org/2000/svg','path');
        path.setAttribute('d', 'M'+x+' '+y+' C'+x+' '+mid+' '+u+' '+mid+' '+u+' '+v);
        svg.append(path);
      }
    }
  }
}

$('start').onclick = $('add').onclick = () => showEditor('add');
$('edit').onclick = () => showEditor('edit');
$('cancel').onclick = () => $('editor').close();
$('select').onchange = preview;
$('form').onsubmit = save;
$('search').oninput = roster;
$('retry').onclick = reload;
new ResizeObserver(draw).observe($('generations'));
window.addEventListener('pageshow', reload);
