import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {start} from '../../../app/main.js'
import {replaceParent} from '../../../app/model.js'

// Bảng thẻ và cặp đối chiếu lập riêng. Đây là bí danh chấm, không phải mã lưu.
const roster={Ben:['An','Bến'],Doi:['An','Đồi'],Tam:['Tâm',''],Phuc:['Phúc',''],Mai:['Mai',''],Son:['Sơn',''],Lien:['Liên',''],Tu:['Tú','']}
const baseline=['Tam-Ben','Phuc-Doi','Ben-Mai','Ben-Son','Lien-Mai','Mai-Tu']
const corrected=['Tam-Ben','Phuc-Doi','Doi-Mai','Ben-Son','Lien-Mai','Mai-Tu']
const blocked=[...baseline,'Tu-Doi']
const detached=['Tam-Ben','Phuc-Doi','Ben-Son','Lien-Mai','Mai-Tu']
const [first,stage]=process.argv.slice(2)
const order=Object.keys(roster)
if (first==='Doi') [order[0],order[1]]=[order[1],order[0]]
const id=key=>order.indexOf(key)+1
const label=k=>'Tên '+JSON.stringify(roster[k][0])+(roster[k][1]?' · Dấu '+JSON.stringify(roster[k][1]):'')
const lookup=(name,note='')=>{
  const key=order.find(k=>roster[k][0]===name && roster[k][1]===note)
  assert.ok(key,'Thẻ lạ '+name+' '+note)
  return key
}
const html=readFileSync(new URL('../../../app/index.html',import.meta.url),'utf8')
const raw=()=>localStorage.getItem('so-gia-pha')
let attempts=0,writes=0,deny=false
const storage={
  getItem:k=>localStorage.getItem(k),
  setItem(k,v){
    attempts++
    if(deny) throw new DOMException('QC','QuotaExceededError')
    localStorage.setItem(k,v)
    writes++
  }
}
// Chỉ mô phỏng các phần tử, thuộc tính, sự kiện cần cho phép thử, không có bố cục.
class N{
  constructor(type){this.typeName=type;this.nodes=[];this.value='';this.textContent='';this.attr={}}
  setAttribute(a,v){this.attr[a]=v}
  append(...a){this.nodes.push(...a)}
  replaceChildren(...a){this.nodes=a}
  focus(){} scrollIntoView(){}
  showModal(){this.open=true}
  close(){this.open=false;this.onclose()}
  reset(){for(const k of ['new-name','new-note'])get(k).value=''}
  get tree(){return [this,...this.nodes.flatMap(n=>n.tree)]}
  all(t){return this.tree.filter(n=>n.typeName===t)}
  cls(s){return this.tree.filter(n=>n.className===s)}
}
const get=k=>document.getElementById(k)
function reload(){
  const elements=new Map()
  for(const [tag,t,k] of html.matchAll(/<(\w+)[^>]*?\bid="([^"]+)"[^>]*>/gu)){
    const e=new N(t)
    e.hidden=tag.includes('hidden')
    elements.set(k,e)
  }
  globalThis.window={localStorage:storage}
  globalThis.document={createElement:t=>new N(t),getElementById:k=>elements.get(k)}
  start()
}
function submit(k='change'){
  let prevented=false
  get(k).onsubmit({preventDefault(){prevented=true}})
  assert.ok(prevented)
}
function add(n,m=''){
  get('new-name').value=n
  get('new-note').value=m
  submit('create')
}
const badge=e=>lookup(e.all('strong')[0].textContent,e.all('small')[0]?.textContent.replace(/^Dấu · /,''))
const listed=k=>get(k).cls('badge').map(badge)
function visit(k,from='registry'){
  const entry=get(from).cls('pick').find(b=>badge(b)===k)
  assert.equal(entry.attr['aria-label'],label(k))
  entry.onclick()
  assert.deepEqual(listed('focus'),[k])
}
function select(k,index=0){
  const field=get('fields').all('select')[index]
  const options=field.all('option').filter(v=>v.textContent===label(k))
  assert.equal(options.length,1)
  field.value=options[0].value
  field.onchange()
  assert.equal(badge(get('fields').cls('preview')[index]),k)
}
function action(p,c,what){
  visit(c)
  const row=get('parents').cls('node').find(r=>badge(r)===p)
  row.all('button').find(b=>b.textContent===what).onclick()
  assert.ok(get('editor').open)
}
function draft(old,newP,c='Mai'){
  const pre=raw(),n=attempts
  action(old,c,'Thay')
  select(newP)
  assert.deepEqual(listed('fields'),[c,old,newP])
  assert.ok(listed('parents').includes(old))
  assert.equal(raw(),pre)
  assert.equal(attempts,n)
}
function attach(p,c){get('link').onclick();select(p);select(c,1);submit()}
function detach(p,c){action(p,c,'Gỡ');assert.deepEqual(listed('fields'),[p,c]);submit()}
function success(run){
  const w=writes,a=attempts
  run()
  assert.equal(attempts,a+1)
  assert.equal(writes,w+1)
  assert.equal(get('editor').open,false)
  assert.match(get('message').textContent,/^Đã /)
}
function failed(run,pattern,store=0){
  const pre=raw(),w=writes,a=attempts
  run()
  assert.match(get('change-error').textContent,pattern)
  assert.equal(get('message').textContent,'')
  assert.equal(get('editor').open,true)
  assert.equal(attempts,a+store)
  assert.equal(writes,w)
  assert.equal(raw(),pre)
  get('cancel').onclick()
}
function audit(expected){
  const n=attempts,pre=raw()
  assert.equal(get('workspace').hidden,false)
  assert.equal(localStorage.length,1)
  assert.deepEqual(listed('registry').sort(),order.toSorted())
  const slots=JSON.parse(pre)
  assert.deepEqual(slots.people.map(({id,name,note})=>[id,lookup(name,note)]).sort(),order.map(k=>[id(k),k]).sort())
  const records=slots.links.map(([p,c])=>order[p-1]+'-'+order[c-1])
  assert.deepEqual(records.sort(),expected.toSorted())
  const parents={},children={},up=[],down=[]
  // Tra toàn bộ từ hai hướng trong giao diện, đối chiếu tách biệt với tập chuẩn.
  for (const key of order){
    visit(key)
    parents[key]=listed('parents').sort()
    up.push(...parents[key].map(p=>p+'-'+key))
  }
  for(const key of order.toReversed()){
    visit(key)
    children[key]=listed('children').sort()
    down.push(...children[key].map(c=>key+'-'+c))
  }
  assert.deepEqual(up.sort(),expected.toSorted())
  assert.deepEqual(down.sort(),expected.toSorted())
  assert.equal(attempts,n)
  assert.equal(raw(),pre)
  return {chaMeMai:parents.Mai,conBen:children.Ben,conDoi:children.Doi,conMai:children.Mai,conTam:children.Tam,conPhuc:children.Phuc,soNguoi:listed('registry').length}
}
reload()
switch(stage){
  case 'lap':
    assert.equal(raw(),null)
    assert.equal(get('empty').hidden,false)
    assert.match(html,/Chỉ dùng dữ liệu giả.*không gửi đi.*Xóa dữ liệu/)
    add('    ')
    assert.match(get('create-error').textContent,/nhập tên/)
    assert.equal(attempts,0)
    add(...roster[first])
    assert.equal(writes,1)
    break
  case 'nhan': {
    assert.deepEqual(listed('registry'),[first])
    assert.deepEqual(listed('children'),[])
    assert.deepEqual(listed('parents'),[])
    add(' an ',roster[first][1].toUpperCase().normalize('NFD'))
    assert.match(get('create-error').textContent,/Đã có người/)
    assert.equal(attempts,0)
    for(const k of order.slice(1))add(...roster[k])
    const links=first==='Ben'?baseline:baseline.toReversed()
    for(const pair of links)success(()=>attach(...pair.split('-')))
    reload()
    audit(baseline)
    for(const [p,c,error] of [['Lien','Mai',/Đã có/],['Mai','Mai',/chính mình/],['Tu','Tam',/vòng/]])failed(()=>attach(p,c),error)
    visit('Tu')
    for(const k of ['Mai','Ben','Tam'])visit(k,'parents')
    visit('Phuc');visit('Doi','children')
    assert.deepEqual(listed('children'),[])
    const disk=JSON.parse(raw()),copy=structuredClone(disk)
    assert.throws(()=>replaceParent(disk,id('Mai'),id('Ben'),id('Lien')),/Đã có liên kết/)
    assert.deepEqual(disk,copy)
    failed(()=>{draft('Ben','Lien');submit()},/Đã có liên kết/)
    reload()
    audit(baseline)
    success(()=>{draft('Ben','Doi');submit()})
    console.log('QC AC-3',first,'Liên bị chặn, giữ đủ 6 cặp. Đổi sang Đồi ghi 1 lần.')
    break
  }
  case 'sau':
    console.log('QC DOI',first,JSON.stringify(audit(corrected)))
    visit('Tu')
    for(const k of ['Mai','Doi','Phuc'])visit(k,'parents')
    for(const k of ['Doi','Mai','Tu'])visit(k,'children')
    visit('Tam');visit('Ben','children');visit('Son','children')
    success(()=>{draft('Doi','Ben');submit()})
    break
  case 'nguoc':
    audit(baseline)
    success(()=>attach('Tu','Doi'))
    audit(blocked)
    failed(()=>{draft('Ben','Doi');submit()},/tạo vòng.*đối chiếu/)
    break
  case 'vong':
    audit(blocked)
    console.log('QC AC-4',first,'Giữ đủ 7 cặp sau chặn vòng. Gỡ Tú → Đồi.')
    success(()=>detach('Tu','Doi'))
    audit(baseline)
    draft('Ben','Doi')
    break
  case 'go':
    audit(baseline)
    deny=true
    failed(()=>{draft('Ben','Doi');submit()},/Chưa lưu.*quyền ghi/,1)
    audit(baseline)
    break
  case 'ghi':
    audit(baseline)
    success(()=>{draft('Ben','Doi');submit()})
    break
  case 'doi': {
    audit(corrected)
    success(()=>detach('Doi','Mai'))
    reload()
    audit(detached)
    success(()=>attach('Doi','Mai'))
    reload()
    audit(corrected)
    visit('Doi');get('focus').all('button')[0].onclick()
    const [name,note]=get('fields').all('input')
    const pre=raw(),a=attempts
    note.value=' BẾN '
    submit()
    assert.match(get('change-error').textContent,/Đã có người/)
    assert.equal(attempts,a)
    assert.equal(raw(),pre)
    name.value='Anh';note.value='Suối'
    success(()=>submit())
    break
  }
  case 'sua':
    roster.Doi=['Anh','Suối']
    audit(corrected)
    visit('Phuc');visit('Doi','children');visit('Mai','children');visit('Doi','parents');visit('Phuc','parents')
    get('link').onclick()
    for (const field of get('fields').all('select')){
      const opts=field.all('option').map(x=>x.textContent)
      assert.ok(opts.includes(label('Doi')))
      assert.ok(opts.every(s=>!s.includes('Đồi')))
    }
    localStorage.setItem('so-gia-pha','{hỏng')
    break
  case 'loi':
    assert.equal(raw(),'{hỏng')
    assert.equal(attempts,0)
    assert.equal(get('workspace').hidden,true)
    assert.match(get('locked').textContent,/khóa ghi/)
    break
  default: assert.fail('Giai đoạn lạ')
}
