import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'

// Mỗi lần chạy nạp cấu trúc HTML mới và dùng lại tệp Web Storage của Node.
const ids = new Map(), nodes = []
class Tag {
  constructor({tag,attrs={},content=[]}, parent=null) {
    this.parent = parent
    this.tag = tag
    nodes.push(this)
    this.attrs = attrs
    this.value = ''
    this.hidden = 'hidden' in attrs
    this.disabled = 'disabled' in attrs
    this.className = attrs.class||''
    if (attrs.id) {
      assert(!ids.has(attrs.id))
      ids.set(attrs.id,this)
    }
    this.items = content.map(t => typeof t==='string'? t:new Tag(t,this))
  }
  get children(){ return this.items.filter(x=>typeof x!=='string') }
  get textContent(){ return this.items.map(x=>typeof x==='string'?x:x.textContent).join('') }
  set textContent(s){ this.items=[String(s)] }
  get visible(){ return !this.hidden && (!this.parent || this.parent.visible) }
  append(...items){ for(const n of items){n.parent=this;this.items.push(n)} }
  replaceChildren(...items){this.items=[];this.append(...items)}
  setAttribute(k,v){ this.attrs[k]=String(v) }
  focus(){assert(this.visible)}
  choose(code) {
    assert.equal(this.tag,'select')
    assert(this.visible && !this.parent.disabled)
    const choice = this.children.filter(c=>c.value===code)
    assert.equal(choice.length,1)
    assert.equal(choice[0].textContent,label[code])
    this.value=choice[0].value
  }
  press() {
    assert.equal(this.tag,'button')
    assert(this.visible && !this.disabled)
    if (this.onclick) return this.onclick()
    assert.equal(this.attrs.type,'submit')
    let form=this.parent
    while(form.tag!=='form'){assert(!form.disabled);form=form.parent}
    let prevented=false
    form.onsubmit({preventDefault(){prevented=true}})
    assert(prevented)
  }
}
new Tag({tag:'document',content:JSON.parse(readFileSync(0,'utf8'))})
const get=id=>{assert(ids.has(id),id);return ids.get(id)}
const submit=id=>nodes.find(tag=>tag.attrs.type==='submit' && (tag.parent===get(id)||tag.parent.parent===get(id))).press()
assert.deepEqual(nodes.filter(n=>n.tag==='script').map(n=>n.attrs),[{type:'module',src:'app.mjs'}])
assert.deepEqual(['name','code','parent','child'].map(id=>nodes.find(n=>n.attrs.for===id).textContent),['Họ và tên','Mã phiếu','Cha/mẹ','Con'])
const phase=process.argv[2], fresh=['entry','negative','error','deletion','fork']
if(fresh.includes(phase)) localStorage.clear()
let accept=true
globalThis.window={localStorage,confirm:q=>{assert(q.includes('?'));return accept}}
globalThis.document={getElementById:get,createElement:tag=>new Tag({tag})}
await import('../../../app/app.mjs')
assert(get('workspace').visible && !get('fatal').visible)
const names={A:'An', B:'Bình', C:'An', D:'Lan', E:'Lan', F:'Bình'}
const label=Object.fromEntries(Object.entries(names).map(([id,n])=>[id,n+' ('+id+')']))
const code=t=>{const p=Object.keys(label).find(k=>label[k]===t);assert(p,t);return p}
const add=(id,name=names[id])=>{
  get('code').value=id
  get('name').value=name
  submit('add')
}
function connect(p,c,msg=/^Đã nối/){
  get('parent').choose(p)
  get('child').choose(c)
  submit('connect')
  const result = get('linkNotice').textContent
  assert.match(result,msg)
  if(!result.startsWith('Đã nối')){
    assert.equal(get('parent').value,p)
    assert.equal(get('child').value,c)
  }
  console.log(phase,p+'>'+c,result)
}
const visit=id=>{
  get('people').children.find(n=>n.textContent===label[id]).press()
  assert.equal(get('current').textContent,label[id])
  assert(get('current').visible)
}
function relatives(dir){
  const out=get(dir).children.map(n=>n.children[0]).filter(Boolean)
  if(!out.length) assert.equal(get(dir).textContent,'Chưa ghi nhận trên bản này')
  return out
}
function walk(start,dir,via){
  visit(start)
  const path=[]
  for(const id of via){
    const target=relatives(dir).find(n=>n.textContent===label[id])
    assert(target)
    target.press()
    path.push(code(get('current').textContent))
    assert.equal(path.at(-1),id)
  }
  return path
}
function inspect(expected,edges) {
  const people=get('people').children.map(n=>code(n.textContent)).sort()
  assert.deepEqual(people,[...expected].sort())
  const up=[],links=[]
  for(const id of people){
    visit(id)
    for(const node of relatives('children')) links.push(id+'>'+code(node.textContent))
    for(const node of relatives('parents')) up.push(code(node.textContent)+'>'+id)
  }
  links.sort()
  assert.deepEqual(up.sort(),links)
  assert.deepEqual(links,edges.slice().sort())
  const state=JSON.parse(localStorage.getItem('gia-pha.ban-thu'))
  assert.deepEqual(state.people.map(p=>p.name+' ('+p.code+')').sort(),people.map(p=>label[p]).sort())
  assert.deepEqual(state.links.map(pair=>pair.join('>')).sort(),links)
  console.log(phase,people.join(','),links.join(','))
  return {people,links}
}
function seed(){
  for(const k of 'ABC') add(k)
  connect('A','B')
  inspect('ABC',['A>B'])
}
function saved(){
  const actual = inspect('ABC',['A>B','B>C'])
  actual.upC=walk('C','parents','BA')
  assert.deepEqual(walk('A','children','BC'),['B','C'])
  console.log('Observed BA_DOI', JSON.stringify(actual))
}
const four=['A>B','B>C','D>C'], branch=['A>B','A>C','B>D','C>D','D>F']
switch(phase){
 case 'entry':
  for(const t of ['Chỉ dùng dữ liệu giả','Lưu trên máy này'])assert(nodes.some(n=>n.visible&&n.textContent===t))
  assert(get('empty').visible && get('chooser').disabled)
  assert.match(get('empty').textContent,/Thêm người/)
  for(const k of 'ABC') add(k)
  for(const [id,name] of [['  ','Mai'],['X','  '],[' A ','Khác']]){
    add(id,name)
    assert.match(get('addNotice').textContent,/nhập đủ|đã dùng/)
    inspect('ABC',[])
  }
  connect('A','B')
  inspect('ABC',['A>B'])
  connect('B','C')
  break
 case 'up': saved();break
 case 'duplicate':
  connect('B','C',/đã được ghi/)
  add('D')
  connect('D','C')
  break
 case 'detach':
  inspect('ABCD',four)
  visit('C')
  const remove=()=>relatives('parents').find(n=>n.textContent===label.B).parent.children[1].press()
  accept=false;remove();inspect('ABCD',four)
  accept=true;visit('C');remove()
  break
 case 'stop':
  inspect('ABCD',['A>B','D>C'])
  walk('C','parents','D');assert.equal(relatives('parents').length,0)
  connect('B','D')
  break
 case 'correct':
  inspect('ABCD',['A>B','D>C','B>D'])
  walk('C','parents','DBA')
  break
 case 'negative':seed();connect('B','A',/vòng/);inspect('ABC',['A>B']);break
 case 'retry':inspect('ABC',['A>B']);connect('B','C');break
 case 'long':
  saved()
  connect('C','A',/vòng/);saved()
  connect('C','C',/chính mình/);saved()
  break
 case 'unchanged':saved();break
 case 'error':{
  seed()
  const storage=Object.getPrototypeOf(localStorage), real=storage.setItem
  storage.setItem=()=>{throw new Error('No write')}
  try {connect('B','C',/^Chưa lưu/)} finally {storage.setItem=real}
  for(const id of ['addNotice','profileNotice'])assert.equal(get(id).textContent,'')
  inspect('ABC',['A>B'])
  break
 }
 case 'recover':inspect('ABC',['A>B']);connect('B','C');break
 case 'restored':saved();break
 case 'deletion':
  seed()
  visit('B');get('remove').press();assert.match(get('profileNotice').textContent,/còn liên hệ/)
  add('E','Lân');assert.equal(get('current').textContent,'Lân (E)')
  get('remove').press();inspect('ABC',['A>B'])
  add('E')
  break
 case 'readd':inspect('ABCE',['A>B']);break
 case 'fork':
  for(const k of 'ABCDF') add(k)
  for(const edge of branch) connect(edge[0],edge[2])
  connect('F','A',/vòng/)
  inspect('ABCDF',branch)
  visit('B');relatives('children')[0].parent.children[1].press()
  connect('F','A',/vòng/)
  break
 case 'verifyFork':
  inspect('ABCDF',['A>B','A>C','C>D','D>F'])
  walk('F','parents','DCA')
  walk('A','children','B');assert.equal(relatives('children').length,0)
  break
 default:throw Error('Unknown stage')
}
