import test from 'node:test'
import assert from 'node:assert/strict'
import { addPerson, editPerson, connect, disconnect, replaceParent, family, validate, blank } from '../model.js'
import { load, save } from '../store.js'

function memory() {
  return {
    raw: null, writes: 0,
    getItem() { return this.raw },
    setItem(key, value) { this.raw = value; this.writes++ }
  }
}

function setup(reverse = false) {
  const disk = memory()
  let book = load(disk)
  const cards = [['An','Bến'],['An','Đồi'],['Tâm'],['Phúc'],['Liên'],['Mai'],['Sơn'],['Tú']]
  if (reverse) cards.reverse()
  for (const [name, note] of cards) book = addPerson(book, name, note)
  const ids = Object.fromEntries(book.people.map(p => [p.note || p.name, p.id]))
  const edges = [['Tâm','Bến'],['Phúc','Đồi'],['Bến','Mai'],['Bến','Sơn'],['Liên','Mai'],['Mai','Tú']]
  for (const [parent, child] of edges) book = connect(book, ids[parent], ids[child])
  disk.raw = JSON.stringify(book)
  return {book:load(disk), disk, ids}
}

function snapshot(book) {
  const aliases = {Bến:'Ben', Đồi:'Doi', Mai:'Mai', Sơn:'Son', Liên:'Lien', Tú:'Tu', Tâm:'Tam', Phúc:'Phuc'}
  const cards = Object.fromEntries(book.people.map(p => [aliases[p.note || p.name], p.id]))
  const list = (name, direction = 'children') =>
    family(book, cards[name])[direction].map(p => aliases[p.note || p.name]).sort()
  return {
    chaMeMai: list('Mai', 'parents'), conBen: list('Ben'), conDoi: list('Doi'), conMai: list('Mai'),
    conTam: list('Tam'), conPhuc: list('Phuc'), soNguoi: book.people.length
  }
}

test('AC-3 · Không mất cặp khi đổi sang Liên. DOI một lần ghi và đổi ngược', () => {
  for (const reverse of [false, true]) {
    const {book, disk, ids} = setup(reverse)
    const original = structuredClone(book)
    const change = next => save(disk, replaceParent(book, ids.Mai, ids.Bến, next))
    assert.throws(() => change(ids.Liên), /đã có/i)
    assert.throws(() => change(ids.Bến), /khác/)
    assert.throws(() => replaceParent(book, ids.Mai, ids.Tâm, ids.Đồi), /không tồn tại/)
    assert.throws(() => change(12345), /không tồn tại/)
    assert.throws(() => change(ids.Mai), /chính mình/)
    assert.equal(disk.writes, 0)
    assert.deepEqual(load(disk), original)
    change(ids.Đồi)
    const after = load(disk)
    assert.equal(disk.writes, 1)
    assert.deepEqual(book, original)
    assert.deepEqual(after.people, original.people)
    assert.deepEqual(after.links, original.links.map(([p,c]) =>
      [p === ids.Bến && c === ids.Mai ? ids.Đồi : p, c]))
    console.log('DOI', JSON.stringify(snapshot(after)))
    save(disk, replaceParent(after, ids.Mai, ids.Đồi, ids.Bến))
    assert.deepEqual(load(disk), original)
  }
})

test('AC-4 · VONG bị từ chối. Gỡ đúng cặp cản rồi thay được', () => {
  const {book, disk, ids} = setup()
  const seven = connect(book, ids.Tú, ids.Đồi)
  disk.raw = JSON.stringify(seven)
  const change = () => save(disk, replaceParent(load(disk), ids.Mai, ids.Bến, ids.Đồi))
  assert.throws(change, /vòng/)
  assert.equal(disk.writes, 0)
  assert.deepEqual(load(disk), seven)
  save(disk, disconnect(load(disk), ids.Tú, ids.Đồi))
  assert.deepEqual(load(disk), book)
  change()
  assert.deepEqual(snapshot(load(disk)).chaMeMai, ['Doi','Lien'])
})

test('AC-5 · Tải lại, lỗi ghi, phục hồi, khóa lạ hay lỗi đọc', () => {
  const {book, disk, ids} = setup()
  const trial = replaceParent(book, ids.Mai, ids.Bến, ids.Đồi)
  assert.deepEqual(load(disk), book)
  const set = disk.setItem
  disk.setItem = () => { throw Error('quota') }
  assert.throws(() => save(disk, trial))
  assert.deepEqual(load(disk), book)
  disk.setItem = set
  save(disk, replaceParent(load(disk), ids.Mai, ids.Bến, ids.Đồi))
  assert.equal(disk.writes, 1)
  assert.deepEqual(load(disk), trial)
  const bad = [{...book, version: 2}, {...book, people:[...book.people,book.people[0]]},
    {...book, links:[[1,555]]}, {...book, links:[...book.links,[ids.Tú,ids.Tâm]]},
    {...book, links:[[2,2]]}, {...book, links:[[1,2],[1,2]]}]
  for (const raw of ['', 'bad', 'null', '[]', ...bad.map(item => JSON.stringify(item))]) {
    disk.raw = raw
    assert.throws(() => load(disk))
    assert.equal(disk.raw, raw)
  }
  disk.getItem = () => { throw Error('blocked') }
  assert.throws(() => load(disk))
  assert.equal(disk.writes, 1)
})

test('AC-1, AC-2 · Danh tính, chuẩn hóa tên và kiểm tra các cặp sai', () => {
  const disk = memory()
  assert.deepEqual(load(disk), blank())
  assert.equal(disk.writes, 0)
  assert.throws(() => addPerson(blank(), '    '), /tên/)
  const one = addPerson(blank(), ' An ', ' Bến ')
  save(disk, one)
  assert.deepEqual(family(load(disk), one.people[0].id), {children:[],parents:[]})
  assert.throws(() => addPerson(one, ' an ', ' BẾN '.normalize('NFD')), /dấu/)
  const two = addPerson(one, 'An', 'Đồi')
  assert.equal(addPerson(two, 'An (Đồi)').people.length, 3)
  const {book, ids} = setup()
  assert.equal(book.links.length, 6)
  assert.throws(() => connect(book, ids.Liên, ids.Mai), /đã có/i)
  assert.throws(() => connect(book, ids.Mai, ids.Mai), /chính mình/)
  assert.throws(() => connect(book, ids.Tú, ids.Tâm), /vòng/)
  validate(connect(book, ids.Tâm, ids.Tú))
  assert.deepEqual(snapshot(book), {
    chaMeMai:['Ben','Lien'], conBen:['Mai','Son'], conDoi:[], conMai:['Tu'], conTam:['Ben'],
    conPhuc:['Doi'], soNguoi:8
  })
})

test('AC-6, AC-7 · Đổi nhãn giữ danh tính, gỡ và nối lại', () => {
  const {book, disk, ids} = setup()
  const after = replaceParent(book, ids.Mai, ids.Bến, ids.Đồi)
  assert.throws(() => editPerson(after, ids.Đồi,'An','Bến'), /dấu/)
  save(disk, editPerson(after, ids.Đồi, 'Anh', 'Suối'))
  const edited = load(disk)
  assert.equal(edited.people.length, 8)
  assert.deepEqual(edited.links, after.links)
  assert.deepEqual(family(edited, ids.Phúc).children, [{id:ids.Đồi, name:'Anh', note:'Suối'}])
  assert.deepEqual(family(edited, ids.Mai).parents.map(p => p.id), [ids.Đồi, ids.Liên])
  save(disk, disconnect(after, ids.Đồi, ids.Mai))
  const less = load(disk)
  assert.deepEqual(less.people, after.people)
  assert.deepEqual(less.links, after.links.filter(([p,c]) => p !== ids.Đồi || c !== ids.Mai))
  assert.deepEqual(snapshot(less).chaMeMai, ['Lien'])
  save(disk, connect(less, ids.Đồi, ids.Mai))
  assert.deepEqual(load(disk).links.sort(), after.links.sort())
})

test('Đường dài qua nhiều đời và hai lối tới cùng một hậu duệ', () => {
  const people = Array.from({length:250}, (_,i) => ({id:i+1, name:'Thẻ ' + i, note:''}))
  const links = people.slice(1).map(p => [p.id-1,p.id])
  const book = validate({...blank(), people, links})
  assert.throws(() => connect(book, 250, 1), /vòng/)
  assert.throws(() => replaceParent(book, 2, 1, 250), /vòng/)
  const next = connect(book, 1, 250)
  assert.deepEqual(family(next,250).parents.map(p => p.id), [249,1])
  assert.equal(book.links.length,249)
})
