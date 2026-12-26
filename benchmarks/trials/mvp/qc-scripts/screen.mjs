import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
class Item {
  constructor(tag,attr={},txt=''){
    this.tag=tag; this.attrs=attr; this.textContent=txt; this.hidden='hidden' in attr
    this.disabled='disabled' in attr; this.open=false; this.value=''
  }
  get firstElementChild(){return this.children[0]}
  set textContent(t){this.text=t;this.children=[]}
  get textContent(){return this.text+this.children.map(c=>c.textContent).join(' ')}
  setAttribute(k,v){this.attrs[k]=v}
  close(){assert.ok(this.open); this.open=false}
  showModal(){assert.equal(this.tag,'dialog');assert.ok(!this.open);this.open=true}
  focus(){this.available()}
  available(){
    for(let p=this;p;p=p.parent){
      assert.ok(!p.hidden&&!p.disabled,p.attrs.id)
      if(p.tag==='dialog')assert.ok(p.open)
      if(p===field('editor') || p===field('guide'))return
    }
    assert.ok(!field('editor').open&&!field('guide').open)
  }
  append(...kids){for (const child of kids){child.parent=this;this.children.push(child)}}
  replaceChildren(...kids){this.children=[];this.append(...kids)}
  all(){return [this,...this.children.flatMap(x=>x.all())]}
  click(){
    this.available();assert.equal(this.tag,'button')
    if(this.onclick)return this.onclick()
    let p=this;while(p && p.tag!=='form')p=p.parent
    assert.ok(p)
    for(const el of p.all())if(!el.disabled&&'required' in el.attrs)assert.ok(el.value)
    let prevented=false;p.onsubmit({preventDefault:()=>{prevented=true}})
    assert.ok(prevented)
  }
}
const nodes=[]
for(const [tag,attr,i,txt] of JSON.parse(readFileSync(0,'utf8'))){
  const el=new Item(tag,attr,txt);nodes.push(el);if(i!==null)nodes[i].append(el)
}
const field=id=>nodes.find(x=>x.attrs.id===id)
const txt=id=>field(id).textContent
const click=id=>field(id).click()
const fill=(id,v)=>{field(id).available();field(id).value=v}
const select=(id,v)=>{
  const el=field(id);const opt=el.children.find(x=>x.value===v);assert.ok(opt)
  fill(id,v);el.onchange();assert.equal(txt(id+'-display'),opt.textContent)
}
const [c,b,t,d]=['P001','P002','P003','P004']
let refuse=false, writes=0
const read=()=>localStorage.getItem('so-gia-pha.thu-nghiem')
globalThis.document={createElement:t=>new Item(t),getElementById:field}
globalThis.window={localStorage:{
  getItem:key=>localStorage.getItem(key),
  setItem:(key,v)=>{writes++; if(refuse)throw new DOMException('full','QuotaExceededError');localStorage.setItem(key,v)}
}}
await import('../../../app/main.mjs')
assert.equal(writes,0)
const rows=()=>field('rows').children
const open=()=>click(rows().length?'add':'start')
const add=(name,note='')=>{click('people-view');open();fill('name',name);fill('note',note);click('save')}
const link=(p,ch)=>{click('pairs-view');open();select('parent',p);select('child',ch);click('save')}
const remove=(which=0)=>{click('pairs-view');rows()[which].children.at(-1).click()}
const pairset=()=>JSON.parse(read()).pairs.map(x=>[x.parent,x.child])
const view=(start,target,path)=>{
  const before=read(), count=writes
  select('from',start);select('to',target);click('find')
  const ids=field('result').all().filter(x=>x.className==='code').map(x=>x.textContent)
  assert.deepEqual(ids,path)
  if(!path.length)assert.match(txt('result'),/Chưa thấy đường đi lên theo dữ liệu đã ghi trong sổ này/)
  assert.equal(read(),before);assert.equal(writes,count)
}
const names=()=>{add('Bình');add('An','chi Tây');add('An','chi Đông')}
const connect=()=>{link(t,b);link(b,c);assert.deepEqual(pairset(),[[t,b],[b,c]])}
switch(process.argv[2]){
  case 'empty':
    assert.equal(read(),null);field('empty').available();assert.match(txt('empty'),/Thêm người đầu tiên/)
    assert.ok(nodes.some(el=>el.text.includes('Chỉ dùng dữ liệu giả')))
    assert.ok(nodes.some(el=>el.text.includes('lưu cục bộ')))
    click('guide-button');click('understood')
    add(' \u00a0\u3000 ');assert.match(txt('error'),/nhập tên/);assert.equal(read(),null)
    fill('name','  Chi ');click('save');assert.equal(writes,1);break
  case 'one':
    assert.equal(txt('pair-count'),'0');assert.equal(rows().length,1);assert.match(txt('rows'),/Chi.*P001/)
    names();break
  case 'people':
    assert.equal(rows().length,4)
    for(const id of ['from','to'])assert.deepEqual(field(id).children.slice(1).map(x=>x.textContent),['Chi · P001','Bình · P002','An · chi Tây · P003','An · chi Đông · P004'])
    connect();break
  case 'before':
    view(c,t,[c,b,t]);select('to',d);assert.equal(txt('result'),'')
    view(c,d,[]);view(t,c,[]);view(c,t,[c,b,t]);remove()
    assert.match(txt('pair-confirm'),/Tây.*P003.*Bình.*P002/);click('save');assert.equal(txt('result'),'')
    assert.deepEqual(pairset(),[[b,c]]);break
  case 'gap':
    assert.equal(rows().length,4);assert.deepEqual(pairset(),[[b,c]])
    view(c,t,[]);view(c,d,[]);link(d,b);break
  case 'reconnect':
    view(c,d,[c,b,d]);view(c,t,[]);assert.deepEqual(pairset(),[[b,c],[d,b]]);break
  case 'rename':
    view(c,d,[c,b,d]);rows()[1].children.at(-1).click();fill('name','Minh Bình');click('save')
    assert.equal(txt('result'),'');break
  case 'after':
    assert.equal(rows().length,4);assert.deepEqual(pairset(),[[b,c],[d,b]])
    view(c,d,[c,b,d]);assert.match(txt('result'),/Minh Bình.*P002.*Đông.*P004/);view(c,t,[]);break
  case 'seed':add('Chi');names();connect();break
  case 'denied':{
    const original=read();refuse=true;view(c,t,[c,b,t]);remove();click('save')
    assert.equal(writes,1);assert.equal(read(),original);assert.equal(txt('notice'),'')
    assert.match(txt('error'),/Chưa lưu/);assert.ok(field('editor').open);assert.equal(rows().length,2);break
  }
  case 'retry':
    assert.deepEqual(pairset(),[[t,b],[b,c]]);view(c,t,[c,b,t]);remove();click('save');assert.match(txt('notice'),/Đã gỡ/);break
  case 'check':assert.deepEqual(pairset(),[[b,c]]);view(c,t,[]);view(c,b,[c,b]);break
  case 'start':
    for(let i=0;i<4;i++)add('Hà','H')
    link(t,b);link(d,b);link(b,c);break
  case 'reject':{
    const before=read()
    view(c,t,[c,b,t]);view(c,d,[c,b,d])
    remove(1);assert.match(txt('pair-confirm'),/P004.*P002/);click('cancel');assert.equal(read(),before)
    rows()[1].children.at(-1).click();click('save')
    view(c,t,[c,b,t]);view(c,d,[])
    link(c,t);assert.match(txt('error'),/vòng/);select('child',d);click('save')
    view(d,t,[d,c,b,t]);break
  }
  case 'verify':
    assert.deepEqual(pairset(),[[t,b],[b,c],[c,d]])
    view(d,t,[d,c,b,t]);view(t,d,[]);break
  case 'reject_links':{
    const before=read()
    for (const [p,ch,why] of [[b,c,/đã có/],[c,c,/chính mình/],[c,t,/vòng/]]) {
      link(p,ch);assert.match(txt('error'),why);assert.equal(read(),before);assert.equal(writes,0);click('cancel')
    }
    break
  }
  case 'extend':
    assert.deepEqual(pairset(),[[t,b],[b,c]])
    link(c,t);assert.match(txt('error'),/vòng/);select('child',d);click('save');break
  case 'extended':
    view(d,t,[d,c,b,t]);assert.deepEqual(pairset(),[[t,b],[b,c],[c,d]]);break
  case 'siblings':
    link(d,b);add('Linh');link(b,'P005');break
  case 'children':
    for (const child of [c,'P005'])for (const parent of [t,d])view(child,parent,[child,b,parent])
    view(t,d,[]);view(d,t,[]);assert.deepEqual(pairset(),[[t,b],[b,c],[d,b],[b,'P005']]);break
  case 'fork':
  case 'other_branch': {
    const [ha,nam,nhi,son,mai,lan]=[c,b,t,d,'P005','P006']
    if (process.argv[2]==='fork') {
      for (const name of ['Hà','Nam','Nhi','Sơn','Mai','Lan'])add(name)
      for (const [p,ch] of [[mai,lan],[son,lan],[nhi,mai],[nam,son],[ha,nhi],[ha,nam]])link(p,ch)
      view(lan,ha,[lan,mai,nhi,ha])
      remove(0);assert.match(txt('pair-confirm'),/Mai.*P005.*Lan.*P006/);click('save');assert.equal(txt('result'),'')
    }
    view(lan,ha,[lan,son,nam,ha]);assert.equal(pairset().length,5);view(lan,mai,[])
    break
  }
  default:throw Error('unknown step')
}
console.log('QC',process.argv[2], 'OK', txt('person-count'),'people,',txt('pair-count'),'pairs')
