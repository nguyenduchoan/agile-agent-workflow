// Chạy với LinkeDOM 0.18.12. Chỉ mô phỏng DOM, không kiểm tra kích thước hiển thị.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {KEY} from '../src/tree.mjs';

const {parseHTML} = await import(process.env.LINKEDOM_PATH
  ? pathToFileURL(process.env.LINKEDOM_PATH).href : 'linkedom');
const markup = readFileSync(new URL('../src/index.html', import.meta.url), 'utf8');
let instance = 0;
let raw;
let failWrite;
const store = {
  getItem(key) {
    assert.equal(key, KEY);
    return raw;
  },
  setItem(key, value) {
    assert.equal(key, KEY);
    if (failWrite) throw new Error('Lỗi ghi thử');
    raw = value;
  },
};

const get = id => document.getElementById(id);
const list = selector => Array.from(document.querySelectorAll(selector));
const text = id => get(id).textContent;
const members = () => list('.member').map(m => m.getAttribute('aria-label'));
const singles = () => list('#singles .member').map(m => +m.dataset.id);
const pairs = () => list('#links li span').map(span => span.textContent);
const arrows = () => list('.arrows g path').map(path => [+path.dataset.parent, +path.dataset.child]);
const saved = () => JSON.parse(raw);
const submit = id => get(id).dispatchEvent(new window.Event('submit', {cancelable: true}));
function enter(name) {
  get('name').value = name;
  submit('add');
}
function choose(id, value) {
  get(id).options[value].selected = true;
  get(id).dispatchEvent(new window.Event('change'));
}
function connect(a, b) {
  choose('parent', a);
  choose('child', b);
  assert.equal(get('connect').querySelector('button').disabled, false);
  submit('connect');
}
function remove(pair) {
  const label = 'Gỡ ' + pair;
  list('#links button').find(b => b.getAttribute('aria-label') === label).click();
}

async function open() {
  const page = parseHTML(markup);
  globalThis.window = page.window;
  globalThis.document = page.document;
  window.localStorage = store;
  // Những API trình duyệt LinkeDOM chưa hỗ trợ.
  globalThis.ResizeObserver = class { observe() {} disconnect() {} };
  for (const dialog of list('dialog')) {
    dialog.showModal = () => { dialog.open = true; };
    dialog.close = () => { dialog.open = false; };
  }
  for (const select of list('select')) {
    Object.defineProperty(select, 'selectedIndex', {
      set(index) { this.options[index].selected = true; }
    });
  }
  get('new-name').select = () => {};
  await import('../src/app.mjs?instance=' + ++instance);
}

async function start() {
  raw = null;
  failWrite = false;
  await open();
  for (const name of [' An ', 'Bình', 'Chi', 'An']) enter(name);
  connect(1, 2);
  connect(2, 3);
  await open();
  assert.deepEqual(singles(), [4]);
  assert.deepEqual(arrows(), [[1, 2], [2, 3]]);
  assert.deepEqual(pairs(), ['An · 1 → Bình · 2', 'Bình · 2 → Chi · 3']);
}

test('AC-1, AC-2 · Cây trống, chặn tên trắng, mã ở cả hai ô chọn sau mở lại', async () => {
  raw = null;
  await open();
  assert.equal(document.documentElement.lang, 'vi');
  assert.equal(get('empty').hidden, false);
  assert.match(text('empty'), /Thêm người/);
  assert.match(document.querySelector('.notice').textContent, /dữ liệu giả.*tại máy.*xóa dữ liệu trình duyệt/);
  enter('   ');
  assert.match(text('add-message'), /Chưa lưu/);
  assert.equal(raw, null);
  enter(' An ');
  assert.deepEqual(members(), ['Sửa tên An · 1']);
  assert.equal(saved().people[0].name, 'An');
  for (const name of ['Bình', 'Chi', 'An']) enter(name);
  await open();
  assert.deepEqual(singles(), [1, 2, 3, 4]);
  for (const id of ['parent', 'child']) {
    const names = Array.from(get(id).options).slice(1).map(option => option.textContent);
    assert.deepEqual(names, ['An · 1', 'Bình · 2', 'Chi · 3', 'An · 4']);
  }
});

test('AC-3, AC-4, AC-5, AC-8 · Vòng bị chặn, sửa nhánh rồi mở lại', async () => {
  await start();
  const before = raw;
  for (const [a, b, reason] of [[2, 2, /khác nhau/], [2, 3, /đã có/], [3, 1, /vòng tổ tiên/]]) {
    connect(a, b);
    assert.match(text('link-message'), reason);
    assert.equal(raw, before);
    await open();
    assert.deepEqual(arrows(), [[1, 2], [2, 3]]);
  }
  connect(3, 1);
  choose('child', 4);
  assert.match(text('preview'), /Chi · 3 là cha\/mẹ của An · 4/);
  submit('connect');
  await open();
  assert.deepEqual(arrows(), [[1, 2], [2, 3], [3, 4]]);
  assert.deepEqual(members(), ['Sửa tên An · 1', 'Sửa tên Bình · 2', 'Sửa tên Chi · 3', 'Sửa tên An · 4']);
  remove('Chi · 3 → An · 4');
  await open();
  assert.deepEqual(singles(), [4]);
  assert.equal(raw, before);
  connect(2, 4);
  await open();
  assert.deepEqual(arrows(), [[1, 2], [2, 3], [2, 4]]);
  assert.deepEqual(pairs(), ['An · 1 → Bình · 2', 'Bình · 2 → Chi · 3', 'Bình · 2 → An · 4']);
});

test('AC-6 · Sửa tên giữ nguyên mã, liên kết và số người', async () => {
  await start();
  document.querySelector('[data-id="2"]').click();
  get('new-name').value = '  ';
  submit('rename');
  assert.match(text('edit-message'), /Chưa lưu/);
  assert.equal(saved().people[1].name, 'Bình');
  get('new-name').value = ' Bảo ';
  submit('rename');
  await open();
  assert.equal(members().length, 4);
  assert.deepEqual(arrows(), [[1, 2], [2, 3]]);
  assert.deepEqual(pairs(), ['An · 1 → Bảo · 2', 'Bảo · 2 → Chi · 3']);
});

test('AC-7, AC-8 · Chi có hai cha/mẹ, gỡ riêng Hà giữ đúng Bình', async () => {
  await start();
  enter('Hà');
  connect(5, 3);
  await open();
  assert.deepEqual(arrows(), [[1, 2], [2, 3], [5, 3]]);
  assert.equal(members().length, 5);
  remove('Hà · 5 → Chi · 3');
  await open();
  assert.deepEqual(arrows(), [[1, 2], [2, 3]]);
  assert.deepEqual(saved().links, [[1, 2], [2, 3]]);
  assert.deepEqual(singles(), [4, 5]);
});

test('AC-9 · Gỡ Bình → Chi khi không ghi được, mở lại, thử lại thành công', async () => {
  await start();
  const before = raw;
  failWrite = true;
  remove('Bình · 2 → Chi · 3');
  assert.match(text('result'), /Chưa lưu/);
  assert.deepEqual(arrows(), [[1, 2], [2, 3]]);
  assert.equal(raw, before);
  await open();
  assert.deepEqual(arrows(), [[1, 2], [2, 3]]);
  failWrite = false;
  remove('Bình · 2 → Chi · 3');
  await open();
  assert.deepEqual(arrows(), [[1, 2]]);
  assert.deepEqual(saved().links, [[1, 2]]);
  assert.equal(members().length, 4);
});

test('Tên là văn bản, bản lỗi chặn chỉnh sửa và không bị ghi đè', async () => {
  await start();
  enter('<b>Tên giả</b>');
  assert.equal(document.querySelector('#singles b'), null);
  assert.equal(saved().people.at(-1).name, '<b>Tên giả</b>');
  for (const invalid of ['{', '', '{"version":7}', 'null']) {
    raw = invalid;
    await open();
    assert.equal(get('blocked').hidden, false);
    assert.equal(get('workspace').hidden, true);
    assert.equal(raw, invalid);
  }
});
