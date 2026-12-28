import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
import {change} from '../../../app/book.mjs'
const data=JSON.parse(readFileSync(0,'utf8'))
class Dom {
  constructor([tag,attr={},kids=[]]){
    this.tag=tag
    this.children=kids.map(x=>new Dom(x))
    this._text=tag==='text'?attr.value:''
    this.className=attr.class
    this.id=attr.id
    this.type=attr.type
    this.value=''
    this.hidden='hidden' in attr
    this.disabled='disabled' in attr
  }
  set textContent(text){this.children=[];this._text=text}
  get textContent(){return this._text+this.children.map(x=>x.textContent).join('')}
  setAttribute(k,v){this[k]=v}
  append(...nodes){this.children.push(...nodes)}
  replaceChildren(...nodes){this._text='';this.children=nodes}
  focus(){}
  showModal(){assert.ok(!this.open);this.open=true}
  close(){this.open=false}
  all(){return [this,...this.children.flatMap(x=>x.all())]}
}
const eq=assert.deepEqual
const only=(xs,why)=>{eq(xs.length,1,why);return xs[0]}
const tag=(node,k)=>node.children.filter(n=>n.tag===k)
const cls=(node,k)=>node.children.filter(n=>n.className===k)
const key=(name,mark)=>mark?name+'/'+mark:name
const display=node=>key(only(tag(node,'strong')).textContent,only(tag(node,'small')).textContent.replace(/^Dấu hiệu · |^Chưa ghi dấu hiệu$/,''))
const cards=node=>cls(node,'person')
const identities=node=>cards(node).map(display)
const asLabel=n=>{const [a,b]=n.split('/');return JSON.stringify(a)+' · '+(b?JSON.stringify(b):'chưa ghi dấu hiệu')}
const D='An/xóm Đồi',B='An/xóm Bến',L='Lá',S='Sơn',M='Mai',C='Cúc',N='Na',T='Tre',O='Mơ'
const base=[[M,D],[C,B],[D,L],[S,L]], after=[[M,D],[C,B],[B,L],[S,L]]
const people=[D,B,L,M,C,S]
const cmp=(a,b)=>eq([...a].sort(),[...b].sort())
const edges=xs=>xs.map(x=>x.join('→')).sort()
let count=0
async function open(initial=null){
  let hash='', cache=initial, writes=0, doc
  const errors={read:false,write:false}
  const storage={
    getItem(k){eq(k,'so-gia-pha');if(errors.read)throw new Error('đọc');return cache},
    setItem(k,v){eq(k,'so-gia-pha');if(errors.write)throw new Error('ghi');cache=v;writes++}
  }
  const get=id=>only(doc.all().filter(n=>n.id===id),'id '+id)
  const query=t=>only(doc.all().filter(n=>n.tag===t))
  async function load(){
    doc=new Dom(data)
    globalThis.document={getElementById:get,querySelector:query,createElement:t=>new Dom([t])}
    globalThis.window={localStorage:storage,location:{hash},history:{replaceState(a,b,h){hash=h;window.location.hash=h}}}
    await import('../../../app/main.mjs?qc='+(++count))
  }
  await load()
  const click=id=>{const el=typeof id==='string'?get(id):id;assert.ok(!el.hidden&&!el.disabled);assert.equal(el.tag,'button');el.onclick()}
  const submit=err=>{
    const before=cache,w=writes
    assert.ok(get('editor').open&&!get('submit').disabled)
    eq(get('submit').type,'submit')
    let prevented=false
    get('form').onsubmit({preventDefault(){prevented=true}})
    assert.ok(prevented)
    const message=get('error').textContent
    if(err){
      assert.match(message,err)
      assert.ok(get('editor').open)
      eq(writes,w);eq(cache,before);eq(get('status').textContent,'')
    }else{
      assert.ok(!get('editor').open,message);eq(writes,w+1)
      assert.match(get('status').textContent,/Đã lưu/)
    }
    return message
  }
  function profile(id,name,err){
    click(id)
    const [n,h='']=name.split('/')
    get('name').value=n; get('mark').value=h
    submit(err)
    if(err)click('cancel')
  }
  const add=name=>profile('add',name)
  const select=n=>{
    click(only(cards(get('list')).filter(k=>display(k)===n),n))
    eq(display(get('current')),n)
    eq(get('title').textContent,n.split('/')[0])
  }
  const branches=()=>cls(get('branches'),'branch')
  const parent=b=>only(identities(b))
  const above=()=>branches().map(parent)
  const below=()=>identities(get('kids'))
  const via=p=>identities(only(cls(only(branches().filter(b=>parent(b)===p)),'grandparents')))
  function choose(n){
    const list=get('candidate')
    list.value=only(tag(list,'option').filter(el=>el.textContent===asLabel(n)),n).value
    list.onchange()
    assert.ok(get('preview').textContent.includes(asLabel(n)))
  }
  function link(p,c,err,fromParent=false){
    select(fromParent?p:c)
    click(fromParent?'linkChild':'link'); choose(fromParent?c:p)
    assert.ok(get('preview').textContent.includes(asLabel(p)+' → '+asLabel(c)))
    submit(err)
    if(err)click('cancel')
  }
  function draft(c,p,n){
    select(c)
    const branch=only(branches().filter(b=>parent(b)===p))
    click(only(branch.all().filter(x=>x.tag==='button'&&x.textContent===(n?'Thay':'Gỡ'))))
    const saved=get('saved').textContent
    assert.ok([asLabel(c),asLabel(p),'Đã ghi'].every(s=>saved.includes(s)))
    if(n){
      assert.ok(get('submit').disabled); choose(n)
      assert.ok(get('preview').textContent.includes('Thay '+asLabel(p)+' bằng '+asLabel(n)+' cho '+asLabel(c)))
      eq(get('saved').textContent,saved)
    }
  }
  const replace=(n=B,err)=>{draft(L,D,n);return submit(err)}
  const raw=()=>cache
  function verify(expected,persons=people){
    cmp(identities(get('list')),persons);eq(get('count').textContent,persons.length+' người')
    const decoded=JSON.parse(cache),lookup=Object.fromEntries(decoded.people.map(p=>[p.id,key(p.name,p.hint)]))
    cmp(Object.values(lookup),persons)
    eq(edges(decoded.edges.map(pair=>pair.map(i=>lookup[i]))),edges(expected))
    const parents=x=>expected.filter(([p,c])=>x===c).map(([p])=>p)
    for(const name of persons){
      select(name)
      cmp(above(),parents(name))
      cmp(below(),expected.filter(([p,c])=>name===p).map(([p,c])=>c))
      for(const p of above())cmp(via(p),parents(p))
    }
  }
  async function both(...args){verify(...args);await load();verify(...args)}
  function facts(){
    select(L)
    const a=only(above().filter(x=>x.startsWith('An/')))
    const f={phuHuynhAn:a.split('xóm ')[1],quaAn:only(via(a)),soNguoi:identities(get('list')).length}
    select(D);f.DoiCoLa=below().includes(L);f.DoiConMai=above().includes(M)
    select(S);f.SonCoLa=below().includes(L)
    select(B);f.BenCoLa=below().includes(L);f.BenConCuc=above().includes(C)
    return f
  }
  return {load,get,query,click,submit,profile,add,select,above,below,choose,link,draft,replace,both,facts,raw,errors}
}
async function setup(rev=false,more=[],pairs=base){
  const x=await open()
  for(const p of [...(rev?[B,D]:[D,B]),S,C,M,L,...more])x.add(p)
  for(const [p,c] of pairs)x.link(p,c,undefined,true)
  return x
}
{
  const x=await open()
  assert.match(x.query('body').textContent,/Chỉ dùng dữ liệu giả.*lưu cục bộ/)
  assert.ok(!x.query('main').hidden&&!x.get('intro').hidden)
  x.profile('start','   ',/nhập tên/)
  x.profile('start',D)
  x.profile('add',' aN / XÓM ĐỒI '.normalize('NFD'),/Trùng/)
  x.add(B);x.add('Hạ')
  x.get('find').value=' AN '; x.get('find').oninput()
  cmp(identities(x.get('list')),[B,D])
  for(const p of [D,B]){
    x.select(p);x.click('edit')
    eq(x.get('mark').value,p.split('/')[1]);x.click('cancel')
  }
  console.log('AC-1 Phiếu trống, phân biệt hai An theo dấu hiệu, Unicode tổ hợp đạt')
}
for(const reverse of [false,true]){
  const x=await setup(reverse)
  const initial=x.raw()
  x.draft(L,D,B);x.choose(M);assert.ok(!x.get('preview').textContent.includes('Bến'));x.click('cancel')
  eq(x.raw(),initial);x.draft(L,D,B);await x.load()
  eq(x.raw(),initial);await x.both(base)
  const before=x.facts()
  x.replace();await x.both(after)
  console.log('AC-2, AC-3 đảo người',reverse,'trước',JSON.stringify(before),'sau',JSON.stringify(x.facts()))
}
{
  const x=await setup()
  x.link(L,C)
  const error=x.replace(B,/tạo vòng/)
  x.click('cancel')
  await x.both([...base,[L,C]])
  x.replace(M)
  await x.both([[M,D],[C,B],[L,C],[M,L],[S,L]])
  console.log('AC-4',error,'Giữ cả năm cạnh, thay bằng Mai đạt')
}
{
  const x=await setup()
  for(const [p,why] of [[L,/chính mình/],[S,/trùng/],[C,/hai phụ huynh/]]){
    x.link(p,L,why)
    await x.both(base)
  }
  x.draft(L,S);x.submit();await x.both(base.slice(0,3))
  x.link(S,L);x.link(S,L,/trùng/,true);await x.both(base)
  console.log('AC-5 ba từ chối, gỡ Sơn vẫn đủ sáu hồ sơ và nối lại một lần đạt')
}
{
  const x=await setup()
  x.replace();x.add(O);x.link(B,O);x.select(B)
  x.profile('edit',' AN / XÓM ĐỒI ',/Trùng/)
  const P='Bình/xóm Bến'
  x.profile('edit',P)
  await x.both([[M,D],[C,P],[P,L],[S,L],[P,O]],[M,D,C,P,L,S,O])
  console.log('AC-6 chống sửa trùng, giữ Cúc và hai con Lá, Mơ khi đổi thành Bình đạt')
}
{
  const x=await setup(),copy=x.raw()
  x.errors.write=true;x.replace(B,/Chưa lưu/);cmp(x.above(),[S,D]);x.click('cancel')
  await x.both(base)
  x.errors.read=true;await x.load()
  assert.ok(!x.get('blocked').hidden&&x.get('add').disabled&&x.query('main').hidden)
  eq(x.raw(),copy)
  x.errors.write=false;x.errors.read=false
  await x.load();await x.both(base);x.replace();await x.both(after)
  console.log('AC-7 lỗi ghi giữ nguyên từng byte, lỗi đọc khóa nhập, khôi phục và thay lại đạt')
}
for(const first of [true,false]){
  const extra=[[D,O],[B,T]]
  const x=await setup(first,[O,T],first?[...extra,...base]:[...base,...extra])
  x.replace();await x.both([...after,...extra],[...people,O,T])
  console.log('AC-8 gắn Mơ trước Lá',first,'đủ hai chiều sáu cặp và tám người đạt')
}
{
  const x=await setup(false,[N])
  x.link(L,N);x.link(N,C)
  const reason=x.replace(B,/vòng/)
  x.click('cancel');await x.both([...base,[L,N],[N,C]],[...people,N])
  x.draft(C,N);x.submit()
  x.replace();await x.both([...after,[L,N]],[...people,N])
  console.log('AC-9',reason,'Sáu cặp giữ nguyên rồi đúng năm cặp sau khi cắt Na → Cúc')
}
{
  // Hai người con trùng tên, hai đường từ Lá đến Cúc. Một cạnh cắt chưa đủ.
  const H='Lá/xóm Suối',R='Rêu'
  const add=[[D,H],[L,N],[N,C],[L,R],[R,C]]
  const x=await setup(true,[H,N,R],[...add,...base.slice().reverse()])
  const all=[...people,H,N,R]
  for(const victim of [R,N]){
    x.replace(B,/vòng/);x.click('cancel');await x.both([...base,...add],all)
    x.draft(C,victim);x.submit();add.splice(add.findIndex(([p,c])=>p===victim&&c===C),1)
  }
  x.replace();await x.both([...after,...add],all)
  console.log('QC riêng, hai Lá và hai đường, gỡ lần lượt Rêu rồi Na đạt')
}
// Mô hình độc lập. Dùng phép loại đỉnh không có cạnh vào để phát hiện chu trình.
{
  const ids=[1,2,3,4],pairs=ids.flatMap(i=>ids.filter(j=>i!==j).map(j=>[i,j]))
  function valid(e){
    if(new Set(edges(e)).size!==e.length||ids.some(id=>e.filter(([,c])=>c===id).length>2))return false
    const left=new Set(ids)
    while(left.size){
      const free=[...left].find(i=>!e.some(([p,c])=>c===i&&left.has(p)))
      if(!free)return false
      left.delete(free)
    }
    return true
  }
  let graphs=0,pass=0,fail=0
  for(let mask=0;mask<2**pairs.length;mask++){
    const seed=pairs.filter((_,i)=>mask&(1<<i))
    if(!valid(seed))continue
    graphs++
    const state={version:1,people:ids.map(id=>({id,name:'Tên '+id,hint:''})),edges:seed}
    const frozen=JSON.stringify(state)
    for(const child of ids)for(const parent of ids)for(const old of [null,...seed.filter(([p,c])=>c===child).map(([p])=>p)]){
      const command={type:old?'replace':'link',child,parent,old}
      const next=[...seed.filter(([p,c])=>p!==old||c!==child),[parent,child]]
      if(old!==parent&&valid(next)){
        const result=change(state,command)
        eq(edges(result.edges),edges(next));eq(result.people,state.people)
        pass++
      }else{
        assert.throws(()=>change(state,command),/chính mình|trùng|hai phụ huynh|vòng|khác người đang thay/)
        fail++
      }
      eq(JSON.stringify(state),frozen)
    }
  }
  assert.ok(graphs>100&&pass>1000&&fail>1000)
  console.log('QC đối chứng bốn người',graphs,'đồ thị hợp lệ,',pass,'lệnh thành công,',fail,'lệnh bị ngăn')
}
// Tách kiểm tra thứ tự cạnh ở mô hình khỏi hai thứ tự thao tác trong mô phỏng.
{
  function* reorder(arr){
    if(!arr.length){yield [];return}
    for(const p of arr)for(const rest of reorder(arr.filter(q=>q!==p)))yield [p,...rest]
  }
  const ids=[...people,O,T], idx=n=>ids.indexOf(n)+1
  let n=0,wrong=0,all=0,lost=0
  const extra=[[D,O],[B,T]],expected=edges([...after,...extra])
  for(const perm of reorder([...base,...extra])){
    n++
    const book={version:1,people:ids.map((p,i)=>({id:i+1,name:p,hint:''})),edges:perm.map(pair=>pair.map(idx))}
    const out=change(book,{type:'replace',old:idx(D),child:idx(L),parent:idx(B)})
    eq(edges(out.edges.map(pair=>pair.map(i=>ids[i-1]))),expected)
    const first=perm.find(pair=>pair[0]===D)
    const substitute=pred=>perm.map(pair=>pred(pair)?[B,pair[1]]:pair)
    const mismatch=arr=>JSON.stringify(edges(arr))!==JSON.stringify(expected)
    if(mismatch(substitute(pair=>pair===first)))wrong++
    if(mismatch(substitute(pair=>pair[0]===D)))all++
    if(mismatch(substitute(pair=>pair[0]===D&&pair[1]===L).filter(pair=>pair[1]!==T)))lost++
  }
  eq([n,wrong,all,lost],[720,360,720,720])
  console.log('AC-8 mô hình, thứ tự đạt',n,'sai con đầu',wrong,'chuyển hết',all,'mất Tre',lost)
}
