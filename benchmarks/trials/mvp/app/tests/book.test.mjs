import test from 'node:test'
import assert from 'node:assert/strict'
import {
  emptyBook, addPerson, editPerson, addPair, removePair, trace, parseBook
} from '../book.mjs'

const people = (...names) => names.reduce((book, name) => addPerson(book, name), emptyBook())

function base() {
  let book = people('Chi', 'Bình')
  book = addPerson(book, 'An', 'chi Tây')
  book = addPerson(book, 'An', 'chi Đông')
  return addPair(addPair(book, 'P003', 'P002'), 'P002', 'P001')
}

test('AC-4 · phân biệt vòng qua ba người với một người khác cùng tên', () => {
  const book = base()
  const before = structuredClone(book)
  assert.throws(() => addPair(book, 'P002', 'P001'), /đã có/)
  assert.throws(() => addPair(book, 'P001', 'P001'), /chính mình/)
  assert.throws(() => addPair(book, 'P001', 'P003'), /vòng/)
  assert.throws(() => addPair(book, 'P003', 'P005'), /tồn tại/)
  assert.throws(() => trace(book, 'P001', 'P001'), /khác nhau/)
  assert.deepEqual(book, before)
  const extended = addPair(book, 'P001', 'P004')
  assert.deepEqual(trace(extended, 'P004', 'P003'), ['P004','P001','P002','P003'])
  assert.deepEqual(book, before)
})

test('AC-9 · gỡ cạnh đầu, đường khác vẫn còn', () => {
  const peopleOnly = people('Hà', 'Nam', 'Nhi', 'Sơn', 'Mai', 'Lan')
  const [ha,nam,nhi,son,mai,lan] = peopleOnly.people.map(p => p.id)
  const book = [[ha,nam],[ha,nhi],[nam,son],[nhi,mai],[son,lan],[mai,lan]]
    .reduce((b, [p,c]) => addPair(b,p,c), peopleOnly)
  const actual = trace(book, lan, ha)
  const viaSon = [lan,son,nam,ha], viaMai = [lan,mai,nhi,ha]
  const [first, second] = actual[1] === son ? [viaSon,viaMai] : [viaMai,viaSon]
  assert.deepEqual(actual, first)
  const revised = removePair(book, actual[1], lan)
  assert.deepEqual(trace(revised, lan, ha), second)
  assert.throws(() => addPair(revised, lan, ha), /vòng/)
  assert.throws(() => removePair(revised, actual[1], lan), /không có/)
})

test('AC-1, AC-2, AC-3, AC-5 · hai con, mỗi con chỉ lần được theo đúng chiều', () => {
  assert.throws(() => addPerson(emptyBook(), ' \t  '), /nhập tên/)
  let b = addPerson(base(), '  Linh  ')
  assert.equal(b.people.at(-1).name, 'Linh')
  assert.equal(trace(b, 'P001', 'P004'), null)
  assert.equal(trace(b, 'P003', 'P001'), null)
  b = addPair(addPair(b, 'P004', 'P002'), 'P002', 'P005')
  for (const child of ['P001', 'P005']) {
    for (const target of ['P003', 'P004']) {
      assert.deepEqual(trace(b,child,target), [child, 'P002', target])
    }
  }
  assert.equal(trace(b, 'P003', 'P004'), null)
  assert.equal(trace(b, 'P004', 'P003'), null)
  assert.equal(b.pairs.length, 4)
})

test('AC-6, AC-7 · sửa cặp và tên vẫn giữ mã', () => {
  const initial = base()
  const revised = removePair(initial, 'P003', 'P002')
  assert.equal(trace(revised, 'P001', 'P003'), null)
  const corrected = addPair(revised, 'P004', 'P002')
  const renamed = editPerson(corrected, 'P002', ' Minh Bình ', '')
  assert.equal(renamed.people[1].name, 'Minh Bình')
  assert.equal(initial.people[1].name, 'Bình')
  assert.deepEqual(renamed.pairs, corrected.pairs)
  assert.deepEqual(trace(renamed, 'P001', 'P004'), ['P001', 'P002', 'P004'])
  assert.throws(() => editPerson(renamed, 'P002', ' ', ''), /nhập tên/)
})

test('Chỉ đọc sổ hợp lệ, kể cả khi lỗi nằm sâu trong dữ liệu', () => {
  const original = base()
  assert.deepEqual(parseBook(JSON.stringify(original)), original)
  for (const text of ['', 'null', '[]', '{', 'false']) assert.throws(() => parseBook(text))
  for (const damage of [
    b => b.version++,
    b => b.people[0].id = 'P002',
    b => b.people[0].name = ' ',
    b => b.people[0].note = null,
    b => b.pairs[0].parent = 'P099',
    b => b.pairs.push({parent:'P001', child:'P003'}),
    b => b.pairs.push(b.pairs[0])
  ]) {
    const damaged = structuredClone(original)
    damage(damaged)
    assert.throws(() => parseBook(JSON.stringify(damaged)))
  }
})
