import {test} from 'node:test';
import assert from 'node:assert/strict';
import {read, change} from '../registry.mjs';

const book = {
  version: 1,
  people: ['An', 'An', 'Mai', 'Bình', 'Sơn', 'Tú'].map((name, index) => ({
    id: String(index), name, year: index < 2 ? '1970' : '', note: ['Đông','Tây'][index] || ''
  })),
  links: [['0','2'], ['0','4'], ['3','2'], ['2','5']]
};
const replace = {type:'replace', child:'2', parent:'0', next:'1'};
test('AC-3: đổi riêng một cặp, giữ nguyên bản gốc và chặn gửi lại lệnh cũ', () => {
  const original = structuredClone(book);
  const updated = change(book, replace);
  assert.deepEqual(updated.links.sort(), [['0','4'],['1','2'],['2','5'],['3','2']]);
  assert.deepEqual(book, original);
  assert.throws(() => change(updated, replace), /không còn/);
  assert.deepEqual(updated.people, original.people);
});

test('AC-1 và AC-2: nhập, chuẩn hóa chữ có dấu và từ chối trùng cả khi sửa', () => {
  const copy = {type:'add', name:'  aN ', year:'1970', note:' TÂY  '.normalize('NFD')};
  assert.throws(() => change(book, copy), /phân biệt/);
  assert.throws(() => change(book, {...copy, type:'edit', id:'0'}), /phân biệt/);
  assert.throws(() => change(book, {...copy, name:'   '}), /tên gọi/);
  const added = change(book, {...copy, name:'  Lan   Anh ', year:''});
  assert.equal(added.people.at(-1).name, 'Lan Anh');
  assert.equal(added.people.at(-1).note, 'TÂY');
  assert.deepEqual(read(JSON.stringify(added)), added);
});

test('AC-5: bác vòng qua ba đời trước và sau đổi hợp lệ, giữ các nhánh bên', () => {
  const extended = change(book, {type:'link', parent:'5', child:'1'});
  assert.throws(() => change(extended, replace), /vòng/);
  const bigger = change(book, {type:'add', name:'Kiều', year:'', note:''});
  const descendant = bigger.people.at(-1).id;
  const base = change(bigger, {type:'link', parent:'5', child:descendant});
  assert.throws(() => change(base, {...replace, next:descendant}), /vòng/);
  const result = change(base, replace);
  assert.throws(() => change(result, {...replace, parent:'1', next:descendant}), /vòng/);
  assert.deepEqual(result.links, [['1','2'],['0','4'],['3','2'],['2','5'],['5',descendant]]);
  assert.throws(() => change(result, {...replace, parent:'1', next:'1'}), /khác/);
  assert.throws(() => change(result, {...replace, parent:'1', next:'3'}), /Đã có/);
});

test('AC-7: chỉ khóa vắng mới cho phép khởi tạo, chặn định dạng lạ và cặp sai', () => {
  assert.equal(read(null).people.length, 0);
  for (const raw of ['', 'null', '{', '{}', '[]']) assert.throws(() => read(raw));
  for (const invalid of [
    {version:2}, {future:true}, {people:[book.people[0], book.people[0]]},
    ...[['0','2'],['0','9'],['0','0'],['5','0'],['0']].map(pair => ({links:[...book.links,pair]}))
  ]) assert.throws(() => read(JSON.stringify({...book,...invalid})));
});
