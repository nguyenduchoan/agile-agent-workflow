import test from 'node:test'
import { readFileSync } from 'node:fs'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import assert from 'node:assert/strict'
import { start } from '../main.js'

const root = new URL('../', import.meta.url)
const html = readFileSync(new URL('index.html', root), 'utf8')

test('Máy chủ tĩnh tại 127.0.0.1 phục vụ đủ trang, kiểu và mô-đun', async t => {
  const server = spawn('python3', ['-B','-u','-m','http.server','0','--bind','127.0.0.1'], {cwd:root})
  t.after(() => server.kill())
  const [line] = await once(server.stdout, 'data')
  const port = /port (\d+)/.exec(line)[1]
  for (const [path, type] of [['index.html','html'],['style.css','css'],['main.js','javascript'],
    ['store.js','javascript'],['model.js','javascript']]) {
    const response = await fetch('http://127.0.0.1:' + port + '/' + path)
    assert.equal(response.status, 200)
    assert.match(response.headers.get('content-type'), new RegExp(type))
    assert.equal(await response.text(), readFileSync(new URL(path,root), 'utf8'))
  }
  assert.match(html, /Chỉ dùng dữ liệu giả/)
  assert.match(html, /default-src 'none'/)
  assert.doesNotMatch(html, /(?:src|href)="https?:/)
})

// Chỉ mô phỏng các thao tác DOM dùng bởi main.js. Không mô phỏng bố cục hoặc trình duyệt.
class Element {
  constructor(tag) { this.tag = tag; this.children = []; this.textContent = '' }
  get text() { return this.textContent + this.children.map(el => el.text).join(' ') }
  setAttribute(key, value) { this[key] = value }
  append(...nodes) { this.children.push(...nodes) }
  replaceChildren(...nodes) { this.children = nodes }
  all(tag) { return this.children.flatMap(el => el.tag === tag ? [el] : el.all(tag)) }
  querySelector(tag) { return this.all(tag)[0] }
  focus() {}
  scrollIntoView() {}
  reset() { byId('new-name').value = byId('new-note').value = '' }
  close() { this.open = false; this.onclose() }
  showModal() { this.open = true }
  submit() { this.onsubmit({preventDefault(){}}) }
}

const byId = id => document.getElementById(id)
function disk() {
  return {
    raw:null, writes:0,
    getItem() { return this.raw },
    setItem(key, value) {
      if (this.blocked) throw Error('quota')
      this.writes++
      this.raw = value
    }
  }
}
function reload(storage) {
  const nodes = {}
  for (const [tag, type, id] of html.matchAll(/<(\w+) [^>]*?id="([^"]+)"[^>]*>/g)) {
    nodes[id] = new Element(type)
    nodes[id].hidden = tag.includes('hidden')
  }
  globalThis.document = {getElementById:id => nodes[id], createElement:tag => new Element(tag)}
  globalThis.window = {localStorage:storage}
  start()
}
function add(name, note = '') {
  byId('new-name').value = name
  byId('new-note').value = note
  byId('create').submit()
}
function pick(name, from = 'registry') {
  byId(from).all('button').find(el => el['aria-label']?.includes('"' + name + '"')).onclick()
}
function set(index, name) {
  const select = byId('fields').all('select')[index]
  select.value = select.children.find(el => el.text.includes('"' + name + '"')).value
  select.onchange()
}
function link(parent, child) {
  byId('link').onclick()
  set(0, parent)
  set(1, child)
  byId('change').submit()
}
function action(name, text) {
  const node = byId('parents').children.find(el => el.text.includes(name))
  node.all('button').find(el => el.text === text).onclick()
}
function replace() {
  pick('Mai')
  action('Bến', 'Thay')
  set(0,'Đồi')
}
function six() {
  const storage = disk()
  reload(storage)
  add('An','Bến')
  add('An','Đồi')
  for (const name of ['Tâm','Phúc','Mai','Tú','Sơn','Liên']) add(name)
  for (const [p,c] of [['Tâm','Bến'],['Phúc','Đồi'],['Bến','Mai'],['Bến','Sơn'],['Liên','Mai'],['Mai','Tú']]) link(p,c)
  assert.match(byId('stats').text, /8 người.*6 liên kết/)
  reload(storage)
  return storage
}

test('AC-1, AC-2 · Mô phỏng lập sổ, kiểm tra hai An, xác nhận chặn ba cặp sai', () => {
  const storage = disk()
  reload(storage)
  assert.equal(byId('empty').hidden, false)
  add('  ')
  assert.match(byId('create-error').text, /tên/)
  add('An','Bến')
  reload(storage)
  assert.match(byId('stats').text, /1 người.*0 liên kết/)
  add(' an ','BẾN')
  assert.match(byId('create-error').text, /dấu/)
  add('An','Đồi')
  add('An (Đồi)')
  assert.equal(byId('registry').all('button').length,3)
  byId('link').onclick()
  assert.match(byId('fields').text, /Tên "An" · Dấu "Đồi".*Tên "An \(Đồi\)"/)
  const base = six()
  const old = base.raw
  for (const pair of [['Liên','Mai'],['Mai','Mai'],['Tú','Tâm']]) {
    link(...pair)
    assert.match(byId('change-error').text, /Chưa lưu/)
    byId('cancel').onclick()
    assert.equal(base.raw, old)
  }
  pick('Tú')
  pick('Mai','parents')
  assert.match(byId('parents').text, /Bến.*Liên/)
  pick('Bến','parents')
  pick('Tâm','parents')
  pick('Phúc')
  pick('Đồi','children')
  assert.match(byId('children').text, /Chưa ghi/)
})

test('AC-3, AC-5 · Mô phỏng dự định, mất phản hồi, từ chối ghi, trùng, thay rồi mở lại', () => {
  const storage = six(), old = storage.raw, writes = storage.writes
  replace()
  assert.match(byId('fields').text, /Con Mai.*Đang ghi An.*Bến.*Đổi sang/)
  assert.match(byId('fields').children.find(el => el.className === 'preview').text, /An.*Đồi/)
  assert.match(byId('parents').text, /Bến.*Liên/)
  reload(storage)
  assert.equal(storage.raw,old)
  replace()
  storage.blocked = true
  byId('change').submit()
  assert.match(byId('change-error').text, /Chưa lưu/)
  assert.match(byId('parents').text, /Bến.*Liên/)
  storage.blocked = false
  reload(storage)
  replace()
  set(0,'Liên')
  byId('change').submit()
  assert.match(byId('change-error').text, /Đã có liên kết/)
  assert.equal(storage.raw,old)
  assert.equal(storage.writes,writes)
  reload(storage)
  pick('Bến')
  assert.match(byId('children').text, /Mai.*Sơn/)
  pick('Liên')
  assert.match(byId('children').text, /Mai/)
  replace()
  byId('change').submit()
  assert.equal(storage.writes,writes + 1)
  reload(storage)
  pick('Tú')
  pick('Mai','parents')
  assert.match(byId('parents').text,/Đồi.*Liên/)
  pick('Đồi','parents')
  pick('Phúc','parents')
  pick('Tâm')
  pick('Bến','children')
  assert.doesNotMatch(byId('children').text,/Mai/)
  pick('Sơn','children')
})

test('AC-4, AC-6, AC-7 · Mô phỏng vòng, gỡ, thay, nối lại và sửa thẻ', () => {
  const storage = six()
  link('Tú','Đồi')
  const old = storage.raw
  replace()
  byId('change').submit()
  assert.match(byId('change-error').text,/vòng/)
  assert.equal(storage.raw,old)
  reload(storage)
  assert.match(byId('stats').text,/7 liên kết/)
  pick('Đồi')
  action('Tú','Gỡ')
  byId('change').submit()
  replace()
  byId('change').submit()
  reload(storage)
  pick('Mai')
  action('Đồi','Gỡ')
  byId('change').submit()
  reload(storage)
  pick('Mai')
  assert.match(byId('stats').text,/8 người.*5 liên kết/)
  assert.doesNotMatch(byId('parents').text,/Đồi/)
  assert.match(byId('parents').text,/Liên/)
  pick('Đồi')
  assert.match(byId('children').text,/Chưa ghi/)
  link('Đồi','Mai')
  reload(storage)
  assert.match(byId('stats').text,/8 người.*6 liên kết/)
  pick('Đồi')
  byId('focus').querySelector('button').onclick()
  const [name,note] = byId('fields').all('input')
  note.value = 'Bến'
  byId('change').submit()
  assert.match(byId('change-error').text,/dấu/)
  name.value = 'Anh'
  note.value = 'Suối'
  byId('change').submit()
  reload(storage)
  pick('Phúc')
  pick('Suối','children')
  pick('Mai','children')
  pick('Suối','parents')
  pick('Phúc','parents')
  byId('link').onclick()
  assert.doesNotMatch(byId('fields').text + byId('registry').text,/Đồi/)
})

test('AC-5 · Dữ liệu hỏng thì khóa ghi và giữ nguyên nơi lưu', () => {
  const storage = disk()
  storage.raw = '{'
  reload(storage)
  assert.match(byId('locked').text, /khóa ghi/)
  assert.equal(byId('workspace').hidden,true)
  assert.equal(storage.raw,'{')
  assert.equal(storage.writes,0)
})
