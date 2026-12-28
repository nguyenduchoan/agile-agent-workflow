import assert from 'node:assert/strict'
import {readFileSync, mkdtempSync, rmSync} from 'node:fs'
import {spawnSync} from 'node:child_process'
import {join} from 'node:path'
import {fileURLToPath} from 'node:url'
import {syncBuiltinESMExports} from 'node:module'
import net from 'node:net'
import {add, connect, disconnect, emptyBook, relatives} from '../../../app/public/family.mjs'
const script=fileURLToPath(import.meta.url)
const [, , step]=process.argv
const appPath='app/public/'
if (!step) {
  const out=mkdtempSync(join(import.meta.dirname,'run-'))
  try {
    for (const [profile,steps] of Object.entries({
      base:['start','names','rename','base','apply','mai','restore','off','on'],
      cycle:['seed','self','loop','shared','paths','cycle4','check4'],
      disk:['prep','fault','retry','gone'],
      same:['twins','detach','audit']
    })) {
      for(const action of steps){
        const p=spawnSync(process.execPath,['--no-warnings','--experimental-webstorage','--localstorage-file='+join(out,profile+'.db'),script,action],{stdio:'inherit',timeout:15000})
        assert.equal(p.status,0,'phase '+action)
      }
    }
  } finally { rmSync(out,{recursive:true,force:true}) }
  // Cross-check all four-person graphs independently by repeatedly stripping roots.
  function acyclic(edges) {
    let live=[1,2,3,4]
    while(live.length){
      const roots=live.filter(x=>edges.every(([a,b])=>b!==x || !live.includes(a)))
      if(!roots.length)return false
      live=live.filter(x=>!roots.includes(x))
    }
    return true
  }
  const ids=[1,2,3,4], pairs=ids.flatMap(x=>ids.map(y=>[x,y]))
  const nonself=pairs.filter(([x,y])=>x!==y)
  let total=0,checks=0
  const code=x=>'0'+x
  const initial=ids.reduce(b=>add(b,'An','Đông'),emptyBook())
  for(let mask=0;mask<(1<<12);mask++){
    const edges=nonself.filter((_,idx)=>mask&(1<<idx))
    if(!acyclic(edges))continue
    total++
    const book=edges.reduce((b,[i,j])=>connect(b,code(i),code(j)),initial)
    const check=(book,expected)=>{
      for(const x of ids) {
        const {parents,children}=relatives(book,code(x))
        for(const [group,index] of [[parents,1],[children,0]]) {
          assert.deepEqual(group.map(p=>p.id).sort(),expected.filter(p=>p[index]===x).map(p=>code(p[1-index])).sort())
        }
      }
    }
    check(book,edges)
    for(const pair of pairs){
      checks++
      const [a,b]=pair.map(code)
      const proposal=[...edges,pair]
      if(edges.includes(pair)){
        assert.throws(()=>connect(book,a,b),/đã có/)
        check(disconnect(book,a,b),edges.filter(e=>e!==pair))
      } else if(acyclic(proposal))check(connect(book,a,b),proposal)
      else assert.throws(()=>connect(book,a,b),/vòng|chính mình/)
      check(book,edges)
    }
  }
  assert.equal(total,543)
  assert.equal(checks,8688)
  console.log('QC PASS: 23 separate processes, simulated DOM with Node file-backed Web Storage. '+total+' DAGs, '+checks+' connection attempts.')
  process.exit(0)
}
const httpCalls=[]
const forbid=(...args)=>{ httpCalls.push(args); throw Error('Network forbidden in QC') }
net.Socket.prototype.connect=forbid
syncBuiltinESMExports()
globalThis.fetch=forbid
const page=readFileSync(appPath+'index.html','utf8')
assert.ok(page.includes("connect-src 'none'"))
for(const file of ['index.html','style.css','landscape.svg','mark.svg']){
  assert.doesNotMatch(readFileSync(appPath+file,'utf8'),/(?:src=|href=|url\()["']?(?:https?:)?\/\//i)
}
const nodes=new Map()
class Widget {
  children=[]; value=''; textContent=''; hidden=false
  set id(id){ nodes.set(id,this) }
  append(...v){ this.children.push(...v) }
  replaceChildren(...v){this.children=v}
  get childElementCount(){return this.children.length}
  showModal(){this.dialogOpen=true}
  close(){this.dialogOpen=false}
  focus(){}
  select(){}
  setAttribute(k,v){this[k]=v}
}
for(const [tag,id] of page.matchAll(/<[^>]*\sid="(\w+)"[^>]*>/g)){
  assert.ok(!nodes.has(id))
  const element=new Widget()
  element.id=id
  element.hidden=/\bhidden\b/.test(tag)
}
function get(id){assert.ok(nodes.has(id),id); return nodes.get(id)}
globalThis.document={getElementById:get,createElement:()=>new Widget()}
globalThis.window={localStorage,fetch:forbid}
await import('../../../app/public/main.mjs')
assert.equal(get('fatal').hidden,true)
const dbKey='gia-pha.so-thu.v1'
const raw=()=>localStorage.getItem(dbKey)
const click=id=>get(id).onclick()
const select=(id,code)=>{const field=get(id);assert.ok(field.children.some(k=>k.value===code));field.value=code;field.onchange()}
const trio=[['Thu',''],['An','Đông'],['An','Tây']]
const five=[...trio,['Bình',''],['Chi','']]
const two=[trio[1],five[3]]
const twins=[trio[1],trio[1],five[3],five[3]]
const base=['0102','0204','0205']
const detached=['0102','0205']
const corrected=[...detached,'0304']
const shared=[...base,'0103','0304']
const name=(code,all)=>all[Number(code)-1]
const label=(code,all)=>['Mã '+code,...name(code,all)].filter(Boolean).join(' · ')
const code=i=>String(i+1).padStart(2,'0')
const current=(id,all)=>{
 assert.equal(get('code').textContent,'Mã '+id)
 assert.deepEqual([get('name').textContent,get('hint').textContent],name(id,all))
}
const member=(n,id,all)=>{
 assert.equal(n.children[0].textContent,name(id,all)[0])
 assert.equal(n.children[1].textContent,['Mã '+id,name(id,all)[1]].filter(Boolean).join(' · '))
}
function check(all,edges) {
  assert.equal(get('start').hidden,true)
  assert.equal(get('desk').hidden,false)
  assert.equal(get('counts').textContent,all.length+' hồ sơ · '+edges.length+' liên kết')
  const saved=JSON.parse(raw())
  assert.deepEqual(saved.people,all.map(([name,hint],i)=>({id:code(i),name,hint})))
  assert.deepEqual(saved.links.map(e=>e.parent+e.child).sort(),[...edges].sort())
  const fwd=[],back=[]
  assert.equal(get('people').children.length,all.length)
  assert.deepEqual(get('lookup').children.map(n=>n.textContent),all.map((_,i)=>label(code(i),all)))
  for(let i=0;i<all.length;i++){
    const id=code(i)
    member(get('people').children[i],id,all)
    get('people').children[i].onclick()
    current(id,all)
    for(const group of ['parents','children']){
      const rows=get(group).children
      assert.ok(rows.length)
      if(rows[0].className==='missing'){
        assert.equal(rows.length,1)
        assert.equal(rows[0].textContent,'Chưa ghi nhận')
      } else for(const row of rows){
        const item=row.children[0], to=item.children[1].textContent.match(/^Mã (\d+)/)[1]
        member(item,to,all)
        assert.equal(row.children[1]['aria-label'],'Gỡ liên kết với '+label(to,all))
        if(group==='parents')back.push(to+id)
        else fwd.push(id+to)
      }
    }
  }
  for(const got of [fwd,back])assert.deepEqual(got.sort(),[...edges].sort())
  console.log(step,'records',all.map(([n,h],i)=>code(i)+' '+n+' '+h).join(' / '),'parents & children match',fwd.join(',')||'none')
}
function submit(error){
  assert.ok(get('popup').dialogOpen)
  const before=raw()
  get('form').onsubmit({preventDefault(){}})
  if(error){
    assert.equal(get('error').hidden,false)
    assert.match(get('error').textContent,error)
    assert.equal(get('status').hidden,true)
    assert.equal(raw(),before)
    console.log(step,'refused, disk unchanged:',get('error').textContent)
    click('cancel')
  } else {
    assert.equal(get('status').hidden,false)
    assert.equal(get('popup').dialogOpen,false)
    assert.notEqual(raw(),before)
  }
}
function create([n,h],err){
  click(get('start').hidden?'create':'first')
  get('fullName').value=n
  get('sign').value=h
  submit(err)
}
function edit(id,n,err){
  select('lookup',id)
  click('edit')
  get('fullName').value=n
  submit(err)
}
function selectors(all){
 for(const field of ['parent','child']){
   assert.deepEqual(get(field).children.slice(1).map(n=>[n.value,n.textContent]),all.map((_,i)=>[code(i),label(code(i),all)]))
 }
}
function link(edge,all,err){
  click('link')
  selectors(all)
  select('parent',edge.slice(0,2));select('child',edge.slice(2))
  const hints=get('fields').children.filter(n=>n.textContent.startsWith('Mã '))
  assert.deepEqual(hints.map(n=>n.textContent),[label(edge.slice(0,2),all),label(edge.slice(2),all)])
  submit(err)
}
function row(group,to){
 const found=get(group).children.filter(n=>n.children[0]?.children[1]?.textContent.split(' · ')[0]==='Mã '+to)
 assert.equal(found.length,1)
 return found[0]
}
function remove(edge,all,fromChild,err){
 const a=edge.slice(0,2),b=edge.slice(2)
 select('lookup',fromChild?b:a)
 row(fromChild?'parents':'children',fromChild?a:b).children[1].onclick()
 assert.deepEqual(get('fields').children.map(n=>n.textContent),['Cha/mẹ',label(a,all),'Con',label(b,all)])
 submit(err)
}
function walk(all,side,...path){
 select('lookup',path[0]);current(path[0],all)
 for(const id of path.slice(1)){row(side,id).children[0].onclick();current(id,all)}
}
function seed(all,edges){
 assert.equal(raw(),null)
 for(const person of all)create(person)
 for(const edge of edges)link(edge,all)
 check(all,edges)
}
const edited=[trio[0],['An Khê','Đông'],trio[2]]
const mai=[...five.slice(0,4),['Mai','']]
switch(step){
 case 'start':
   assert.match(page,/Bản thử cục bộ.*dữ liệu giả.*một thẻ.*Xóa dữ liệu trang có thể làm mất sổ/)
   assert.equal(get('start').hidden,false)
   assert.equal(get('desk').hidden,true)
   create(['   ',''],/khoảng trắng/)
   assert.equal(raw(),null)
   create(['  Thu  ',''])
   check(trio.slice(0,1),[]);break
 case 'names':
   check(trio.slice(0,1),[])
   create(trio[1]);create(trio[2]);check(trio,[])
   click('link');selectors(trio);click('cancel')
   edit('02','   ',/khoảng trắng/);check(trio,[])
   edit('02','An Khê');check(edited,[]);break
 case 'rename':
   check(edited,[]);edit('02','An');check(trio,[]);break
 case 'base':
   check(trio,[]);create(five[3]);create(five[4])
   for(const edge of base)link(edge,five)
   check(five,base);break
 case 'apply':
   check(five,base)
   walk(five,'parents','04','02','01')
   for(const id of ['04','05'])walk(five,'children','01','02',id)
   link('0204',five,/đã có/);check(five,base)
   edit('05','Mai');check(mai,base);break
 case 'mai':
   check(mai,base);walk(mai,'children','01','02','05');walk(mai,'parents','05','02','01')
   edit('05','Chi');check(five,base);break
 case 'restore':
   check(five,base);remove('0204',five,true);check(five,detached);break
 case 'off':
   check(five,detached);link('0304',five);check(five,corrected);break
 case 'on':
   check(five,corrected);walk(five,'parents','04','03');walk(five,'parents','05','02','01')
   walk(five,'children','03','04');break
 case 'seed':seed(five,base);break
 case 'self':check(five,base);link('0101',five,/chính mình/);check(five,base);break
 case 'loop':check(five,base);link('0401',five,/tạo vòng/);check(five,base);break
 case 'shared':check(five,base);link('0103',five);link('0304',five);check(five,shared);break
 case 'paths':
   check(five,shared)
   for(const via of ['02','03'])walk(five,'parents','04',via,'01')
   link('0405',five);check(five,[...shared,'0405']);break
 case 'cycle4':check(five,[...shared,'0405']);link('0501',five,/tạo vòng/);check(five,[...shared,'0405']);break
 case 'check4':check(five,[...shared,'0405']);break
 case 'prep':seed(two,['0102']);break
 case 'fault': {
   check(two,['0102'])
   let attempts=0,proposed
   const original=Storage.prototype.setItem
   Storage.prototype.setItem=function(k,v){attempts++;proposed=[k,JSON.parse(v)];throw new DOMException('QC','QuotaExceededError')}
   try{remove('0102',two,false,/Chưa lưu/)}finally{Storage.prototype.setItem=original}
   assert.equal(attempts,1)
   assert.equal(proposed[0],dbKey)
   assert.deepEqual(proposed[1].links,[])
   check(two,['0102']);break
 }
 case 'retry':check(two,['0102']);remove('0102',two,true);check(two,[]);break
 case 'gone':check(two,[]);break
 case 'twins':seed(twins,['0103','0104','0203','0204']);break
 case 'detach':
   check(twins,['0103','0104','0203','0204'])
   remove('0203',twins,false);check(twins,['0103','0104','0204']);break
 case 'audit':
   check(twins,['0103','0104','0204']);walk(twins,'parents','03','01')
   walk(twins,'children','02','04');break
 default:throw Error(step)
}
assert.equal(httpCalls.length,0)
process.exit(0)
