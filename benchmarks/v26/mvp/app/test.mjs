import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { key, openBook } from './book.mjs'

// Dùng bản HTML làm nguồn các id. Chỉ mô phỏng các thao tác DOM trang này dùng.
const html = readFileSync(new URL('index.html', import.meta.url), 'utf8')
class Element {
  constructor(tagName) {
    this.tagName = tagName
    this.children = []
    this.value = ''
    this.text = ''
  }
  append(...nodes) { this.children.push(...nodes) }
  replaceChildren(...nodes) { this.children = nodes }
  set textContent(value) { this.text = String(value); this.replaceChildren() }
  get textContent() { return this.text + this.children.map(n => n.textContent).join('') }
  setAttribute(name, value) { this[name] = value }
  focus() {}
  submit() { this.onsubmit({preventDefault() {}}) }
  click() { this.onclick() }
}

function start() {
  const store = {
    saved: null,
    getItem(k) {
      assert.equal(k, key)
      if (this.failRead) throw Error()
      return this.saved
    },
    setItem(k, v) {
      assert.equal(k, key)
      if (this.failWrite) throw Error()
      this.saved = v
    }
  }
  globalThis.window = { localStorage: store, confirm: () => true }
  const elements = {}
  globalThis.document = { createElement: tag => new Element(tag), getElementById: id => elements[id] }
  function reopen() {
    for (const [,tag,id] of html.matchAll(/<(\w+)\b[^>]*?\bid="([^"]+)"/g)) {
      elements[id] = new Element(tag)
    }
    mount()
  }
  function add(code, name) {
    elements.code.value = code
    elements.name.value = name
    elements.add.submit()
  }
  function link(p, c) {
    elements.parent.value = p
    elements.child.value = c
    elements.connect.submit()
  }
  function select(index) { elements.people.children[index].click() }
  function row(group, index = 0) { return elements[group].children[index].children }
  function state() { return JSON.parse(store.saved) }
  function seed() { add(' A ', ' An '); add('B','Bình'); add('C','An'); link('A','B') }
  reopen()
  return { elements, store, reopen, add, link, state, select, row, seed }
}

globalThis.document = undefined
const { mount } = await import('./app.mjs')

test('AC-1 và AC-7 · nhập người, chặn xóa hai đầu, thay phiếu rời', () => {
  const { elements: el, add, link, select, state, reopen, store } = start()
  assert.match(html, /dữ liệu giả/)
  assert.match(html, /máy này/)
  assert.equal(el.empty.hidden, false)
  assert.equal(store.saved, null)
  add(' A ', ' An ')
  add('B', 'Bình')
  add('C', 'An')
  assert.deepEqual(state().links, [])
  assert.deepEqual(el.people.children.map(node => node.textContent), ['An (A)','Bình (B)','An (C)'])
  const initial = store.saved
  for (const [code, name] of [[' ','Tên'], ['D','  '], [' A ', 'Anh']]) {
    add(code,name)
    assert.ok(el.addNotice.textContent.length)
    assert.equal(store.saved, initial)
  }
  link('A','')
  assert.match(el.linkNotice.textContent, /chọn/)
  assert.equal(store.saved, initial)
  link('A','B')
  const linked = store.saved
  for (const index of [0,1]) {
    select(index)
    el.remove.click()
    assert.match(el.profileNotice.textContent, /liên hệ/)
    assert.equal(store.saved, linked)
  }
  add('E','Lân')
  el.remove.click()
  assert.equal(state().people.length,3)
  add('E','Lan')
  reopen()
  assert.deepEqual(state().people,[{code:'A',name:'An'},{code:'B',name:'Bình'},{code:'C',name:'An'},{code:'E',name:'Lan'}])
  assert.deepEqual(state().links,[['A','B']])
})

test('AC-2 và AC-3 · phân biệt mã, tra hai chiều, chặn vòng', () => {
  const { elements: el, seed, link, select, row, state, reopen, store } = start()
  seed()
  const initial = store.saved
  link('B','A')
  assert.match(el.linkNotice.textContent, /vòng/)
  assert.equal(el.parent.value,'B')
  assert.equal(el.child.value,'A')
  assert.equal(store.saved, initial)
  reopen()
  assert.deepEqual(state().links,[['A','B']])
  assert.deepEqual(el.child.children.slice(1).map(n=>n.textContent),['An (A)','Bình (B)','An (C)'])
  link('B','C')
  reopen()
  select(2)
  assert.equal(el.current.textContent,'An (C)')
  const upC = []
  for (const expected of ['Bình (B)','An (A)']) {
    assert.equal(el.parents.children.length, 1)
    row('parents')[0].click()
    assert.equal(el.current.textContent, expected)
    upC.push(el.current.textContent.match(/\((.)\)$/)[1])
  }
  for (const expected of ['Bình (B)','An (C)']) {
    assert.equal(el.children.children.length, 1)
    row('children')[0].click()
    assert.equal(el.current.textContent, expected)
  }
  const actual = {people:state().people.map(p=>p.code),links:state().links.map(pair=>pair.join('>')),upC}
  console.log('BA_DOI', JSON.stringify(actual))
  assert.deepEqual(actual,{people:['A','B','C'],links:['A>B','B>C'],upC:['B','A']})
  const after = store.saved
  for (const code of ['A','C']) {
    link('C',code)
    assert.match(el.linkNotice.textContent,/vòng|chính mình/)
    assert.equal(store.saved, after)
  }
})

test('AC-4 và AC-5 · hai cha mẹ, gỡ một cặp và sửa sau khi mở lại', () => {
  const { elements:el, seed, link, add, select, row, reopen, state } = start()
  seed()
  link('B','C')
  link('B','C')
  assert.match(el.linkNotice.textContent,/đã/)
  add('D','Lan')
  link('D','C')
  reopen()
  select(2)
  assert.equal(el.parents.children.length,2)
  assert.equal(row('parents',1)[0].textContent,'Lan (D)')
  assert.deepEqual(state().links,[['A','B'],['B','C'],['D','C']])
  row('parents')[1].click()
  reopen()
  assert.deepEqual(state().links,[['A','B'],['D','C']])
  assert.equal(state().people.length,4)
  select(1)
  assert.match(el.children.textContent,/Chưa ghi nhận trên bản này/)
  link('B','D')
  reopen()
  select(2)
  for (const expected of ['Lan (D)','Bình (B)','An (A)']) {
    assert.equal(el.parents.children.length,1)
    row('parents')[0].click()
    assert.equal(el.current.textContent,expected)
  }
})

test('AC-6 · lỗi ghi không công bố bản mới, thử lại chỉ ghi một cặp', () => {
  const { elements:el, seed, link, select, reopen, store, state } = start()
  seed()
  store.failWrite = true
  link('B','C')
  assert.match(el.linkNotice.textContent,/^Chưa lưu/)
  assert.equal(el.child.value,'C')
  assert.equal(el.parent.value,'B')
  assert.match(el.children.textContent,/Chưa ghi nhận/)
  select(2)
  assert.match(el.parents.textContent,/Chưa ghi nhận/)
  store.failWrite = false
  reopen()
  assert.deepEqual(state().links,[['A','B']])
  link('B','C')
  reopen()
  assert.deepEqual(state().links,[['A','B'],['B','C']])
})

test('Sai cấu trúc, lỗi đọc, sai phiên bản và vòng đều khóa ghi', () => {
  const { elements:el, seed, reopen, store, state } = start()
  seed()
  const book = state()
  for (const raw of ['{', 'null', '{}', {...book,version:2}, {...book,links:[['A','X']]},
     {...book,links:[['A','B'],['B','A']]}, {...book,links:[['A','B'],['A','B']]},
     {...book,people:[...book.people,book.people[0]]}]) {
    store.saved = typeof raw === 'string' ? raw : JSON.stringify(raw)
    const before = store.saved
    reopen()
    assert.equal(el.fatal.hidden,false)
    assert.equal(el.workspace.hidden,true)
    assert.equal(store.saved,before)
  }
  store.failRead = true
  reopen()
  assert.equal(el.workspace.hidden,true)
})

test('Vòng qua nhánh thứ hai, mã chứa dấu, tên có thẻ và thao tác hủy', () => {
  const { add, elements:el, link, reopen, select, row, store, state } = start()
  for (const code of ['A','B>C','A>B','C','__proto__']) add(code, '<em>An</em>')
  link('A','B>C')
  link('A>B','C')
  link('A','A>B')
  link('C','A')
  assert.match(el.linkNotice.textContent,/vòng/)
  reopen()
  select(0)
  assert.equal(el.current.textContent, '<em>An</em> (A)')
  const before = store.saved
  window.confirm = () => false
  row('children')[1].click()
  assert.equal(store.saved,before)
  window.confirm = () => true
  row('children')[1].click()
  assert.deepEqual(state().links,[['A>B','C'],['A','A>B']])
  assert.throws(()=>openBook(store).connect('A','missing'), /chọn/i)
})

test('Thay đổi bản lưu ngoài trang và xóa người cuối cùng', () => {
  const { elements:el, add, store, reopen, state } = start()
  add('A','An')
  const old = store.saved
  store.saved = '{'
  add('B','Bình')
  assert.match(el.addNotice.textContent,/^Chưa lưu/)
  assert.equal(el.count.textContent,'1')
  assert.equal(store.saved,'{')
  store.saved = old
  reopen()
  el.remove.click()
  assert.equal(el.current.textContent,'')
  assert.deepEqual(state().people,[])
  reopen()
  assert.equal(el.empty.hidden,false)
  assert.equal(el.chooser.disabled,true)
})
