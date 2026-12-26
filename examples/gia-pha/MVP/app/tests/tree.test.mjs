import test from 'node:test';
import assert from 'node:assert/strict';
import { add, rename, connect, disconnect, read, write, KEY } from '../src/tree.mjs';

function storage() {
  const entries = new Map();
  return {
    getItem: key => entries.get(key) ?? null,
    setItem: (key, value) => entries.set(key, value),
  };
}

function threeGenerations() {
  const store = storage();
  let tree = read(store);
  for (const name of [' An ', 'Bình', 'Chi', 'An']) tree = add(tree, name);
  write(store, connect(connect(tree, 1, 2), 2, 3));
  return store;
}

test('AC-7, AC-8, AC-9 · Gỡ đúng Hà → Chi sau lỗi ghi khi Chi có hai cha/mẹ', () => {
  const store = threeGenerations();
  write(store, connect(add(read(store), 'Hà'), 5, 3));
  const before = read(store);
  assert.deepEqual(before.links, [[1, 2], [2, 3], [5, 3]]);
  const broken = {setItem() { throw new Error('Hết chỗ'); }};
  assert.throws(() => write(broken, disconnect(before, 5, 3)), /Hết chỗ/);
  assert.deepEqual(before, read(store));
  write(store, disconnect(read(store), 5, 3));
  assert.deepEqual(read(store), {...before, links: [[1, 2], [2, 3]]});
});

test('AC-1, AC-2, AC-3 · Cắt khoảng trắng, hai An khác mã, đọc lại đúng chiều', () => {
  const empty = read(storage());
  assert.throws(() => add(empty, ' \t  '), /nhập tên/);
  assert.deepEqual(empty.people, []);
  const saved = read(threeGenerations());
  assert.deepEqual(saved.people, ['An', 'Bình', 'Chi', 'An'].map((name, i) => ({id: i + 1, name})));
  assert.deepEqual(saved.links, [[1, 2], [2, 3]]);
});

test('AC-4, AC-5 · Không tự nối, lặp cặp, ngược dòng hay nối mã lạ', () => {
  const store = threeGenerations();
  const original = read(store);
  assert.throws(() => connect(original, 2, 2), /khác nhau/);
  assert.throws(() => connect(original, 2, 3), /đã có/);
  assert.throws(() => connect(original, 2, 1), /vòng tổ tiên/);
  assert.throws(() => connect(original, 3, 1), /vòng tổ tiên/);
  assert.throws(() => connect(original, 3, 5), /hồ sơ/);
  assert.deepEqual(original, read(store));
  write(store, connect(original, 3, 4));
  assert.deepEqual(read(store).links, [[1, 2], [2, 3], [3, 4]]);
});

test('AC-6 · Đổi tên vẫn giữ mã và các cặp', () => {
  const store = threeGenerations();
  const before = read(store);
  assert.throws(() => rename(before, 2, ' '), /nhập tên/);
  assert.deepEqual(before, read(store));
  write(store, rename(before, 2, ' Bảo '));
  assert.deepEqual(read(store).people[1], {id: 2, name: 'Bảo'});
  assert.deepEqual(read(store).links, before.links);
  assert.equal(read(store).people.length, 4);
});

test('AC-8 · Đính chính giữa hai lần mở, giữ đủ người', () => {
  const store = threeGenerations();
  const original = read(store);
  write(store, connect(original, 3, 4));
  write(store, disconnect(read(store), 3, 4));
  assert.deepEqual(read(store), original);
  write(store, connect(read(store), 2, 4));
  assert.deepEqual(read(store).links, [[1, 2], [2, 3], [2, 4]]);
});

test('AC-5, AC-7 · Hai đường hội tụ hợp lệ, vòng ẩn sau một nhánh vẫn bị chặn', () => {
  let tree = add(read(threeGenerations()), 'Hà');
  for (const pair of [[1, 4], [4, 3], [2, 5]]) tree = connect(tree, ...pair);
  assert.throws(() => connect(tree, 5, 1), /vòng tổ tiên/);
  assert.throws(() => connect(tree, 3, 1), /vòng tổ tiên/);
  assert.deepEqual(disconnect(tree, 4, 3).links, [[1, 2], [2, 3], [1, 4], [2, 5]]);
});

test('Kho lưu · Từ chối ghi bản lỗi, từ chối đọc bản lỗi hoặc phiên bản lạ', () => {
  const store = threeGenerations();
  const good = read(store);
  for (const bad of [
    null, {}, {...good, version: 2}, {...good, people: [{id: 1, name: '   '}]},
    {...good, people: [...good.people, good.people[0]]},
    ...[[3, 1], [1, 2], [2, 2], [2], [1, 9], null].map(link => ({...good, links: [...good.links, link]})),
  ]) {
    assert.throws(() => write(store, bad));
    assert.deepEqual(read(store), good);
    assert.throws(() => read({getItem: () => JSON.stringify(bad)}));
  }
  for (const raw of ['', '{']) {
    store.setItem(KEY, raw);
    assert.throws(() => read(store));
    assert.equal(store.getItem(KEY), raw);
  }
});
