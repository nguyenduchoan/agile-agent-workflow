import { test } from 'node:test';
import assert from 'node:assert/strict';
import { empty, change, parents, children, validate, load, save } from '../book.mjs';

function people(...names) {
  return names.reduce((book, name) => change(book, { type: 'add', name }), empty());
}

const link = (book, parent, child) => change(book, { type: 'link', parent, child });
const replace = (book, old, parent, child) => change(book, { type: 'replace', old, parent, child });

test('AC-8 Chuyển đúng người con, giữ cả hai nhóm anh chị em và chặn lệnh cũ', () => {
  const book = link(link(link(people('Đồi','Bến','Lá','Mơ','Tre'), 1,4), 2,5), 1,3);
  const next = replace(book, 1,2,3);
  assert.deepEqual(children(book, 1), [4,3]);
  assert.deepEqual(children(next, 1), [4]);
  assert.deepEqual(children(next, 2), [5,3]);
  assert.throws(() => replace(next, 1,2,3), /không còn/);
  assert.deepEqual(replace(next, 2,1,3), book);
});

test('AC-1 và AC-6 Chuẩn hóa từng trường, không gộp khi đổi tên, giữ dấu', () => {
  const book = change(empty(), {type:'add', name:'   Lá  ', hint:' Đồi '});
  assert.deepEqual(book.people[0], {id:1, name:'Lá', hint:'Đồi'});
  assert.throws(() => change(book, {type:'add', name:' Lá ',hint:' ĐỒI '}), /Trùng/);
  const next = change(book, {type:'add', name:'La',hint:'Đồi'});
  assert.equal(next.people.length, 2);
  const distinct = change(change(next, {type:'add', name:'a.b', hint:'c'}), {type:'add', name:'a', hint:'b.c'});
  assert.equal(distinct.people.length, 4);
});

test('AC-5 và AC-9 Hai đường hội tụ, vòng xa và đường bị cắt', () => {
  let book = people('Gốc', 'A', 'B', 'Chung', 'Kết');
  for (const [p,c] of [[1,2],[1,3],[2,4],[3,4]]) book = link(book,p,c);
  assert.doesNotThrow(() => link(book,5,1));
  for (let i=6; i<=130; i++) {
    book = change(book,{type:'add', name:String(i)});
    book = link(book, i === 6 ? 4 : i-1, i);
  }
  book = link(book,130,5);
  assert.throws(() => link(book,5,1), /vòng/);
  book = link(book,2,5);
  assert.throws(() => replace(book,1,5,2), /vòng/);
  assert.throws(() => replace(book,130,2,5), /trùng/);
  assert.throws(() => replace(book,130,130,5), /khác/);
  const cut = change(book,{type:'unlink',old:80,child:81});
  const clear = change(cut,{type:'unlink',old:2,child:5});
  assert.deepEqual(parents(link(clear,5,1),1), [5]);
  assert.deepEqual(parents(replace(clear,1,5,2),2), [5]);
});

test('AC-7 Khóa đọc bản hỏng, phiên bản lạ, người và cạnh không hợp lệ', () => {
  const valid = people('A', 'B','C','D');
  assert.equal(validate(valid), valid);
  const invalid = [
    null, {}, {...valid,version:2}, {...valid, people: [valid.people[0],valid.people[0]]},
    {...valid,people:[{id:0,name:'A',hint:''}]},
    {...valid,people:[{id:1,name:' A ',hint:''}]},
    ...[[[1,5]],[[1,1]],[[1,2],[1,2]],[[1,2],[2,3],[3,1]],[[1,4],[2,4],[3,4]],[[3,2,4]]]
      .map(edges => ({...valid,edges}))
  ];
  for (const bad of invalid) assert.throws(() => load({getItem:()=>JSON.stringify(bad)}));
  const disk = {getItem(){return JSON.stringify(valid)},setItem(){throw Error('quota')}};
  assert.throws(() => save(disk,valid,{type:'link',parent:1,child:2}), /Chưa lưu/);
  assert.deepEqual(load(disk),valid);
  assert.deepEqual(valid.edges,[]);
});
