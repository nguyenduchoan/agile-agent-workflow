// Exercise the production handlers with local controls. No browser or layout is simulated.
import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { mount } from '../ui.mjs'
import { key } from '../storage.mjs'

const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8')

class Control {
  constructor() {
    this.children = []
    this.value = this.text = ''
    this.open = false
  }
  set textContent(value) { this.text = value; this.children = [] }
  get textContent() { return this.text + this.children.map(c => c.textContent).join(' ') }
  get firstElementChild() { return this.children[0] }
  get last() { return this.children.at(-1) }
  setAttribute(k,v) { this[k] = v }
  append(...children) { this.children.push(...children) }
  replaceChildren(...children) { this.text = ''; this.children = children }
  focus() {}
  showModal() { this.open = true }
  close() { this.open = false }
  click() { assert.ok(!this.hidden && !this.disabled); this.onclick() }
  select(value) {
    assert.ok(!this.disabled && this.children.some(option => option.value === value))
    this.value = value
    this.onchange()
  }
  submit() { this.onsubmit({ preventDefault() {} }) }
}

class Store {
  data = null
  writes = 0
  getItem(k) {
    assert.equal(k,key)
    if (this.broken) throw Error('read')
    return this.data
  }
  setItem(k,v) {
    assert.equal(k,key)
    if (this.refuse) throw Error('write')
    this.writes++
    this.data = v
    if (this.breakAfter) this.broken = true
  }
}

function load(store = new Store()) {
  const controls = new Map()
  for (const match of html.matchAll(/<[^>]*\bid="([^"]+)"[^>]*>/g)) {
    const c = new Control()
    assert.ok(!controls.has(match[1]))
    controls.set(match[1],c)
    c.hidden = /\bhidden\b/.test(match[0])
  }
  function field(id) {
    assert.ok(controls.has(id), 'missing ' + id)
    return controls.get(id)
  }
  mount({getElementById:field, createElement:() => new Control()}, () => store)
  const click = id => field(id).click()
  const rows = () => field('rows').children
  const save = () => field('change').submit()
  function open() {
    click(field('add').hidden ? 'start' : 'add')
    assert.ok(field('editor').open)
  }
  function person(name, note = '') {
    click('people-view')
    open()
    assert.ok(!field('name').disabled && field('parent').disabled)
    field('name').value = name
    field('note').value = note
    save()
  }
  function link(parent, child) {
    click('pairs-view')
    if (!field('editor').open) open()
    assert.ok(!field('parent').disabled && field('name').disabled)
    field('parent').select(parent)
    field('child').select(child)
    save()
    return field('error').textContent
  }
  function remove(index) {
    click('pairs-view')
    rows()[index].last.click()
    assert.ok(field('parent').disabled && field('name').disabled)
    save()
  }
  function trace(start, target) {
    field('from').select(start)
    field('to').select(target)
    field('trace').submit()
    return field('result').textContent
  }
  return {store,field,click,rows,save,person,link,remove,trace}
}

const [chi, binh, tay, dong, linh] = ['P001','P002','P003','P004','P005']

function base() {
  const page = load()
  page.person('Chi')
  page.person('Bình')
  page.person('An', 'chi Tây')
  page.person('An', 'chi Đông')
  assert.equal(page.link(tay, binh), '')
  assert.equal(page.link(binh, chi), '')
  return load(page.store)
}

test('AC-1, AC-2 · trống, sửa tên trắng, mở lại, đối chiếu mã và chi', () => {
  assert.match(html, /Chỉ dùng dữ liệu giả/)
  assert.match(html, /lưu cục bộ/)
  const a = load()
  assert.equal(a.store.writes, 0)
  assert.equal(a.field('start-label').textContent, 'Thêm người')
  assert.ok(!a.field('empty').hidden && a.field('find').disabled)
  a.person('    ')
  assert.match(a.field('error').textContent,/nhập tên/)
  assert.equal(a.store.writes, 0)
  a.field('name').value = ' Chi '
  a.save()
  assert.equal(a.store.writes, 1)
  const b = load(a.store)
  assert.equal(b.rows().length, 1)
  assert.match(b.rows()[0].textContent,/Chi.*P001/)
  assert.equal(b.field('pair-count').textContent,'0')
  b.person('Bình')
  b.person('An',' chi Tây ')
  b.person('An','chi Đông')
  const c = load(a.store)
  assert.equal(c.rows().length,4)
  for (const id of ['from','to']) {
    assert.deepEqual(c.field(id).children.slice(1).map(o=>o.textContent),
      ['Chi · P001','Bình · P002','An · chi Tây · P003','An · chi Đông · P004'])
  }
})

test('AC-3, AC-4 · đổi đích, tra ngược, thử nối lỗi rồi chỉ đổi mã con', () => {
  const p = base()
  const before = p.store.writes
  assert.match(p.trace(chi,tay),/Một đường.*Chi.*P001.*Bình.*P002.*An.*Tây.*P003/)
  p.field('to').select(dong)
  assert.equal(p.field('result').textContent, '')
  assert.match(p.trace(chi,dong),/Chưa thấy đường đi lên/)
  assert.match(p.trace(tay,chi),/Chưa thấy đường đi lên/)
  assert.match(p.trace(chi,chi),/khác nhau/)
  assert.match(p.link(binh,chi),/đã có/)
  assert.match(p.link(chi,chi),/chính mình/)
  assert.match(p.link(chi,tay),/vòng/)
  assert.equal(p.store.writes,before)
  assert.equal(load(p.store).field('pair-count').textContent,'2')
  p.field('child').select(dong)
  p.save()
  assert.equal(p.store.writes,before + 1)
  assert.match(load(p.store).trace(dong,tay),/P004.*P001.*P002.*P003/)
})

test('AC-5 · hai con đến hai đích, không tự nối hai An', () => {
  const p = base()
  p.link(dong,binh)
  p.person('Linh')
  p.link(binh,linh)
  const b = load(p.store)
  b.click('pairs-view')
  assert.equal(b.rows().length,4)
  for (const from of [chi,linh]) for (const to of [tay,dong]) {
    assert.match(b.trace(from,to),new RegExp(from+'.*P002.*'+to))
  }
  assert.match(b.trace(tay,dong),/Chưa thấy/)
  assert.match(b.trace(dong,tay),/Chưa thấy/)
})

test('AC-6, AC-7 · đính chính, mở lại giữa hai thao tác, sửa tên', () => {
  const p = base()
  assert.match(p.trace(chi,tay),/P001.*P002.*P003/)
  p.remove(0)
  assert.equal(p.field('result').textContent,'')
  const afterRemoval = load(p.store)
  assert.equal(afterRemoval.rows().length,4)
  afterRemoval.click('pairs-view')
  assert.equal(afterRemoval.rows().length,1)
  assert.match(afterRemoval.rows()[0].textContent,/P002.*P001/)
  for (const id of [tay,dong]) assert.match(afterRemoval.trace(chi,id),/Chưa thấy/)
  afterRemoval.link(dong,binh)
  const afterFix = load(p.store)
  assert.match(afterFix.trace(chi,tay),/Chưa thấy/)
  assert.match(afterFix.trace(chi,dong),/P001.*P002.*Đông.*P004/)
  afterFix.rows()[1].last.click()
  afterFix.field('name').value = 'Minh Bình'
  afterFix.save()
  assert.equal(afterFix.field('result').textContent,'')
  const renamed = load(p.store)
  assert.equal(renamed.rows().length,4)
  assert.equal(renamed.field('pair-count').textContent,'2')
  assert.match(renamed.trace(chi,dong), /P001.*Minh Bình.*P002.*Đông.*P004/)
  assert.match(renamed.trace(chi,tay),/Chưa thấy/)
})

test('AC-8 · từ chối ghi khi gỡ, còn hai cặp, thử lại thành công', () => {
  const p = base()
  const before = p.store.data
  p.store.refuse = true
  p.trace(chi,tay)
  p.remove(0)
  assert.equal(p.store.data,before)
  assert.equal(p.field('notice').textContent,'')
  assert.match(p.field('error').textContent,/Chưa lưu/)
  assert.ok(p.field('editor').open)
  assert.equal(p.rows().length,2)
  assert.match(p.field('result').textContent,/P001.*P002.*P003/)
  const b = load(p.store)
  assert.equal(b.field('pair-count').textContent,'2')
  assert.match(b.trace(chi,tay),/P001.*P002.*P003/)
  b.store.refuse = false
  b.remove(0)
  assert.equal(b.rows().length,1)
  assert.match(b.rows()[0].textContent,/P002.*P001/)
  assert.match(load(b.store).trace(chi,tay),/Chưa thấy/)
})

test('AC-9 · hai nhánh hội tụ, gỡ bước đầu của đường vừa tìm thấy', () => {
  const p = load()
  for (const name of ['Hà','Nam','Nhi','Sơn','Mai','Lan']) p.person(name)
  for (const [x,y] of [[1,2],[1,3],[2,4],[3,5],[4,6],[5,6]]) p.link('P00'+x,'P00'+y)
  const throughSon = /P006.*P004.*P002.*P001/, throughMai = /P006.*P005.*P003.*P001/
  const first = p.trace('P006','P001')
  const sonFirst = throughSon.test(first)
  assert.match(first,sonFirst ? throughSon : throughMai)
  p.remove(sonFirst ? 4 : 5)
  assert.match(p.trace('P006','P001'),sonFirst ? throughMai : throughSon)
})

test('Chưa xác minh sau ghi và lỗi lúc mở đều ngăn sửa', () => {
  const p = base()
  p.store.breakAfter = true
  p.remove(0)
  assert.ok(p.field('workspace').hidden)
  assert.match(p.field('problem').textContent,/Chưa xác minh/)
  assert.equal(p.field('notice').textContent,'')
  assert.match(load(p.store).field('problem').textContent,/Không đọc được/)
  p.store.broken = false
  assert.equal(load(p.store).field('pair-count').textContent,'1')
  p.store.data = '{'
  const corrupted = load(p.store)
  assert.ok(corrupted.field('workspace').hidden)
  assert.equal(p.store.data,'{')
})

test('Bản đã đổi ngoài trang, không ghi đè. Tên có ký tự HTML còn nguyên văn', () => {
  const p = base()
  const second = load(p.store)
  const text = '<img src=x onerror=alert(1)>'
  second.person(text)
  const saved = p.store.data
  assert.equal(second.field('from').last.textContent, text + ' · P005')
  p.remove(0)
  assert.match(p.field('problem').textContent,/đã thay đổi/)
  assert.equal(p.store.data,saved)
})
