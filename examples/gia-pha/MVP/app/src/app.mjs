import {add, rename, connect, disconnect, read, write} from './tree.mjs';
import {renderDiagram} from './diagram.mjs';

const get = id => document.getElementById(id);
const parent = get('parent'), child = get('child');
const name = get('name'), newName = get('new-name');

let tree;
let editing;
let timer;

function clearMessages() {
  clearTimeout(timer);
  for (const element of document.querySelectorAll('.message, #result')) element.textContent = '';
}

function report(id, message, error = false) {
  const element = get(id);
  element.classList.toggle('error', error);
  element.textContent = message;
  if (id === 'result') timer = setTimeout(() => { element.textContent = ''; }, 6000);
}

function save(action, messageId) {
  clearMessages();
  let next;
  try {
    next = action();
  } catch (error) {
    report(messageId, 'Chưa lưu. ' + error.message, true);
    return false;
  }
  try {
    write(window.localStorage, next);
  } catch {
    report(messageId, 'Chưa lưu. Hãy kiểm tra dung lượng và quyền lưu trên máy rồi thử lại.', true);
    return false;
  }
  tree = next;
  render();
  return true;
}

function label(id) {
  return tree.people.find(p => p.id === id).name + ' · ' + id;
}

function options(select, prompt) {
  const previous = select.value;
  const placeholder = document.createElement('option');
  placeholder.value = '';
  placeholder.textContent = prompt;
  select.replaceChildren(placeholder);
  for (const {id} of tree.people) {
    const option = document.createElement('option');
    option.value = String(id);
    option.textContent = label(id);
    if (previous === option.value) option.selected = true;
    select.append(option);
  }
  select.disabled = tree.people.length < 2;
}

function preview() {
  const ready = parent.value && child.value;
  get('connect').querySelector('button').disabled = !ready;
  get('preview').textContent = ready
    ? label(+parent.value) + ' là cha/mẹ của ' + label(+child.value) + '.'
    : tree.people.length < 2 ? 'Thêm ít nhất hai người để nối quan hệ.' : 'Đối chiếu mã trước khi lưu.';
}

function openEdit(person) {
  clearMessages();
  editing = person.id;
  get('edit-title').textContent = 'Sửa tên · Mã ' + editing;
  newName.value = person.name;
  get('edit').showModal();
  newName.select();
}

function renderPairs() {
  get('pairs').hidden = !tree.links.length;
  const items = tree.links.map(([a, b]) => {
    const item = document.createElement('li');
    const text = document.createElement('span');
    const pair = label(a) + ' → ' + label(b);
    text.textContent = pair;
    const button = document.createElement('button');
    button.className = 'quiet';
    button.textContent = 'Gỡ';
    button.setAttribute('aria-label', 'Gỡ ' + pair);
    button.addEventListener('click', () => {
      if (save(() => disconnect(tree, a, b), 'result')) report('result', 'Đã lưu. Đã gỡ ' + pair + '.');
    });
    item.append(text, button);
    return item;
  });
  get('links').replaceChildren(...items);
}

function render() {
  get('stats').textContent = tree.people.length + ' người · ' + tree.links.length + ' quan hệ';
  options(parent, 'Chọn cha/mẹ');
  options(child, 'Chọn con');
  preview();
  renderDiagram(tree, openEdit);
  renderPairs();
}

get('add').addEventListener('submit', event => {
  event.preventDefault();
  if (save(() => add(tree, name.value), 'add-message')) {
    report('add-message', 'Đã lưu ' + label(tree.people.at(-1).id) + '.');
    name.value = '';
  }
  name.focus();
});

get('connect').addEventListener('submit', event => {
  event.preventDefault();
  const a = +parent.value, b = +child.value;
  if (save(() => connect(tree, a, b), 'link-message')) {
    report('link-message', 'Đã lưu ' + label(a) + ' → ' + label(b) + '.');
    parent.selectedIndex = 0;
    child.selectedIndex = 0;
    preview();
  }
});

get('rename').addEventListener('submit', event => {
  event.preventDefault();
  if (save(() => rename(tree, editing, newName.value), 'edit-message')) {
    get('edit').close();
    report('result', 'Đã lưu ' + label(editing) + '.');
  }
});

get('cancel').addEventListener('click', () => get('edit').close());
get('guide').addEventListener('click', () => get('instructions').showModal());
get('reload').addEventListener('click', () => location.reload());
for (const select of [parent, child]) {
  select.addEventListener('change', () => {
    clearMessages();
    preview();
  });
}

try {
  tree = read(window.localStorage);
} catch {
  get('blocked').hidden = false;
}
if (tree) {
  get('workspace').hidden = false;
  render();
}
