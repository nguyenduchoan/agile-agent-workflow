import {get,walk,load,log,disk,key,raw,faults,checkIntro} from './dom.mjs';
import assert from 'node:assert/strict';

const group = process.argv[2];
const cards={
  AD:['An','1970','xóm Đông'], AT:['An','1970','xóm Tây'],
  M:['Mai','',''], B:['Bình','',''], S:['Sơn','',''], T:['Tú','',''],
  C:['Chi','',''], X:['Mai','','bờ sông']
};
// Phiếu đối chiếu được khai báo độc lập với các hàm đồ thị của trang.
const base=['AD>M','AD>S','B>M','M>T'];
const doi=['AT>M','AD>S','B>M','M>T'];
const khac=['AD>M','AT>S','B>M','M>T'];
const six=['AD','AT','B','M','S','T'];
const words=k=>[cards[k][0],cards[k][1]||'Chưa rõ năm',cards[k][2]].filter(Boolean).join(' · ');
const click=id=>get(id).onclick();
const type=(id,v)=>{get(id).value=v;};
const submit=()=>get('form').onsubmit({preventDefault(){}});
const text=id=>get(id).textContent;
const decode=n=>{
  const shown=n.children[1].children.map(c=>c.textContent).join(' · ');
  const matches=Object.keys(cards).filter(k=>words(k)===shown);
  assert.equal(matches.length,1,shown);
  return matches[0];
};
const select=k=>{
  const rows=get('list').children.filter(n=>decode(n)===k);
  assert.equal(rows.length,1,k);
  rows[0].onclick();
  assert.equal(text('headline'),words(k));
};
function choose(k) {
  const choices=get('select').children.filter(n=>n.textContent===words(k));
  assert.equal(choices.length,1,'Không phân biệt được lựa chọn '+k);
  type('select',choices[0].value);
  get('select').onchange();
}
function entry(k) {
  click(get('welcome').hidden?'add':'start');
  for (const [i,id] of ['name','year','note'].entries())type(id,cards[k][i]);
}
function addLink(parent,child) { select(child); click('link'); choose(parent); }
function amend(child,from,to) {
  select(child);
  const label=(to?'Đổi ':'Gỡ ')+words(from);
  const controls=walk(get('parents')).filter(n=>n.attr['aria-label']===label);
  assert.equal(controls.length,1,label); controls[0].onclick();
  if(to)choose(to);
  assert.equal(text('target'),'Người con · '+words(child));
  const preview=get('preview').children.map(n=>n.children.map(c=>c.textContent));
  if(to){
    assert.deepEqual(preview.slice(0,2),[['Từ',words(from)],['Sang',words(to)]]);
    if(child==='M'&&from==='AD')assert.deepEqual(preview[2],['Vẫn giữ cha mẹ',words('B')]);
  }
}
function save(){
  const n=log.length;submit();assert.equal(get('editor').open,false,text('error'));
  assert.equal(log.length,n+1);assert.match(text('status'),/Đã lưu/);
}
function reject(reason){
  const n=log.length,old=raw();submit();
  assert.equal(get('editor').open,true);assert.match(text('error'),reason);
  assert.equal(log.length,n);assert.equal(raw(),old);click('cancel');
}
const tags=id=>get('generations').children.filter(n=>n.id===id).flatMap(n=>n.querySelectorAll('.node').map(decode)).sort();
function observe(){
  assert.equal(get('workspace').hidden,false);assert.equal(get('book').hidden,false);
  const nguoi=get('list').children.map(decode).sort();
  const parents={},children={},up={};
  for (const k of nguoi){
    select(k);assert.deepEqual(tags('focus'),[k]);
    parents[k]=tags('parents'); children[k]=tags('children');up[k]=tags('grandparents');
  }
  const state={chaMeMai:parents.M,conDong:children.AD,conTay:children.AT,
    doiTrenTu:up.T,chaMeSon:parents.S,chaMeTu:parents.T,nguoi};
  return {state,parents,children,up};
}
function verify(pairs,keys=six) {
  const actual=observe();
  const {parents,children,up,state}=actual;
  assert.deepEqual(state.nguoi,[...keys].sort());
  const data=JSON.parse(raw());
  const ids=Object.fromEntries(data.people.map(p=>{
    const k=keys.find(k=>JSON.stringify([p.name,p.year,p.note])===JSON.stringify(cards[k]));
    assert.ok(k,p.name);return [p.id,k];
  }));
  assert.deepEqual(Object.values(ids).sort(),state.nguoi);
  assert.deepEqual(data.links.map(([a,b])=>ids[a]+'>'+ids[b]).sort(),[...pairs].sort());
  const expectedParents=k=>pairs.map(s=>s.split('>')).filter(([a,b])=>b===k).map(([a])=>a).sort();
  for(const k of keys) {
    assert.deepEqual(parents[k],expectedParents(k),k+' cha mẹ');
    assert.deepEqual(children[k],pairs.map(s=>s.split('>')).filter(([a,b])=>a===k).map(([,b])=>b).sort(),k+' con');
    assert.deepEqual(up[k],[...new Set(expectedParents(k).flatMap(expectedParents))].sort(),k+' ông bà');
  }
  if(keys.includes('T')){
    select('T');
    const mother=get('parents').querySelectorAll('.node').find(n=>decode(n)==='M');
    assert.ok(mother);mother.onclick();assert.equal(text('headline'),words('M'));
    assert.deepEqual(tags('parents'),state.doiTrenTu);
  }
  return actual;
}
async function seed(reversePeople=false,reverseLinks=false){
  disk.removeItem(key);await load();checkIntro();
  for(const k of ['M','B','S','T',...(reversePeople?['AT','AD']:['AD','AT'])]){entry(k);save();}
  for (const pair of (reverseLinks?[base[1],base[0],...base.slice(2)]:base)){
    addLink(...pair.split('>'));save();
  }
  verify(base);
}
const stablePeople=()=>JSON.parse(raw()).people;
function assertPrompt(){
  assert.equal(get('editor').open,false);
  assert.equal(text('status'),'');
}
// Quyết định chỉ từ cây đang hiện cùng phiếu DOI, chưa dùng biến bản lưu.
function decision(){
  assertPrompt();
  const {parents,children,state}=observe();
  const fromTop=Object.keys(children).flatMap(k=>children[k].map(c=>k+'>'+c)).sort();
  const fromBottom=Object.keys(parents).flatMap(k=>parents[k].map(p=>p+'>'+k)).sort();
  if(JSON.stringify(fromTop)!==JSON.stringify(fromBottom)||state.nguoi.join()!==six.join())return 'dừng kiểm tra';
  if(fromTop.join()===[...base].sort().join()&&state.doiTrenTu.join()==='AD,B')return 'cần đổi';
  if(fromTop.join()===[...doi].sort().join()&&state.doiTrenTu.join()==='AT,B')return 'đã xong';
  return 'dừng kiểm tra';
}

if(group==='trial'){
  await load();checkIntro();
  entry('M');type('name',' \t ');reject(/tên gọi/);
  assert.equal(raw(),null); entry('M');save();await load();verify([],['M']);
  await seed();
  entry('AD');reject(/phân biệt/);addLink('AD','M');reject(/Đã có/);
  await load();verify(base);
  console.log('QC AC-1/2 đã kiểm tên trống, năm thiếu, hai xóm, các cặp, nối lặp và trùng dấu hiệu.');
  for(const rev of [false,true]) for(const inv of [false,true]) for (const child of ['M','S']){
    await seed(rev,inv);
    const old=stablePeople();
    amend(child,'AD','AT');save();
    await load();assertPrompt();const pairs=child==='M'?doi:khac;
    const report=verify(pairs);
    assert.deepEqual(stablePeople(),old);
    assert.deepEqual(report.children.B,['M']);
    assert.equal([...report.state.conDong,...report.state.conTay].filter(k=>k==='M').length,1);
    addLink('AT',child);reject(/Đã có/);
    await load();verify(pairs);
    if(!rev&&!inv)console.log('QC '+(child==='M'?'DOI':'KHAC'),JSON.stringify(report.state));
  }
  // Chỉ tạo hai trạng thái sai trong kho thử tách biệt.
  await seed();amend('M','AD','AT');save();
  const pristine=raw();
  for (const fault of ['SA','QC']){
    const book=JSON.parse(pristine);
    const id=k=>book.people.find(p=>p.name===cards[k][0]&&p.note===cards[k][2]).id;
    if(fault==='SA')book.links=book.links.filter(([p,c])=>p!==id('B')||c!==id('M'));
    else book.links=book.links.map(([p,c])=>p===id('AD')&&c===id('S')?[p,id('M')]:[p,c]);
    disk.setItem(key,JSON.stringify(book));await load();
    assert.equal(decision(),'dừng kiểm tra');
    const actual=observe();
    if(fault==='SA'){
      assert.deepEqual(actual.children.B,[]);assert.deepEqual(actual.state.chaMeMai,['AT']);
      assert.deepEqual(actual.state.doiTrenTu,['AT']);
    } else {
      assert.deepEqual(actual.state.conDong,['M']);assert.deepEqual(actual.state.conTay,['M']);
      assert.deepEqual(actual.state.chaMeSon,[]);assert.deepEqual(actual.state.chaMeMai,['AD','AT','B']);
    }
    assert.throws(()=>verify(doi),assert.AssertionError);
    console.log('QC bác bản sai '+fault,JSON.stringify(actual.state));
  }
  disk.setItem(key,pristine);await load();verify(doi);
  await seed();
  for(const [attempt,reason] of [
    [()=>addLink('M','M'),/chính mình/],[()=>addLink('T','AD'),/vòng/],
    [()=>amend('M','AD','T'),/vòng/],[()=>amend('M','AD','B'),/Đã có/]
  ]) {attempt();reject(reason);await load();verify(base);}
  amend('M','AD','AT');save();await load();verify(doi);
  await seed();
  entry('C');save();addLink('T','C');save();
  for(const [from,pairs] of [['AD',base],['AT',doi]]){
    amend('M',from,'C');reject(/vòng/);await load();verify([...pairs,'T>C'],[...six,'C']);
    if(from==='AD'){amend('M','AD','AT');save();}
  }
  console.log('QC AC-5 bốn lần bác riêng và hai lần bác vòng sâu trước, sau lần đổi đúng.');
  await seed();
  const prior=raw(),n=log.length;
  amend('M','AD','AT');faults.write=true;submit();
  assert.match(text('error'),/Chưa lưu.*Mai.*xóm Đông/);assert.equal(raw(),prior);
  assert.equal(log.length,n+1);assert.deepEqual(tags('parents'),['AD','B']);
  click('cancel');verify(base);
  await load();const failed=verify(base);console.log('QC AC-6',JSON.stringify(failed.state));
  faults.write=false;amend('M','AD','AT');save();await load();verify(doi);
  assert.equal(log.length,n+2);
  await seed();amend('M','AD','AT');click('cancel');await load();
  assert.equal(decision(),'cần đổi');verify(base);
  const intact=raw(), count=log.length;
  amend('M','AD','AT');faults.read=true;submit();
  assert.equal(get('workspace').hidden,true);assert.equal(get('blocked').hidden,false);assert.equal(raw(),intact);
  await load();assert.equal(get('blocked').hidden,false);assert.equal(get('workspace').hidden,true);
  faults.read=false;click('retry');verify(base);assert.equal(log.length,count);
  disk.setItem(key,'{');await load();assert.equal(get('blocked').hidden,false);
  assert.equal(raw(),'{');assert.equal(log.length,count);
  disk.setItem(key,intact);click('retry');verify(base);
  const identities=stablePeople().map(p=>p.id);
  select('S');click('edit');type('name','Sơn Hải');save();cards.S[0]='Sơn Hải';
  await load();verify(base);amend('S','AD');save();await load();
  verify(['AD>M','B>M','M>T']);addLink('AD','S');save();await load();verify(base);
  assert.deepEqual(stablePeople().map(p=>p.id),identities);cards.S[0]='Sơn';
  console.log('QC AC-7/8 hủy, đọc lỗi, dữ liệu hỏng, đổi tên, gỡ, nối lại giữ mã.');
  // Ca ngoài bộ chính. Hai người con cùng tên, hai cha mẹ của Mai, sửa đầu đứng thứ hai.
  await seed();entry('X');save();addLink('B','X');save();
  const original=raw();
  amend('M','B','AT');faults.write=true;submit();assert.match(text('error'),/Chưa lưu/);
  assert.equal(raw(),original);faults.write=false;save();
  await load();verify(['AD>M','AD>S','AT>M','M>T','B>X'],[...six,'X']);
  console.log('QC hai Mai, thay Bình bằng An Tây sau lỗi ghi và thử ngay trong hộp cũ. Bình vẫn nối riêng Mai bờ sông.');
}
else if(group==='before'){
  await seed();amend('M','AD','AT');assert.equal(get('editor').open,true);
  process.exit(0);
}
else if(group==='inspect-before'){
  await load();const result=decision();assert.equal(result,'cần đổi');verify(base);
  console.log('QC AC-7 tiến trình mới sau ngắt trước ghi',result);
}
else if(group==='after'){
  await load();verify(base);amend('M','AD','AT');faults.stop=true;submit();
  assert.fail('Phải dừng ngay sau setItem');
}
else if(group==='inspect-after'){
  await load();const result=decision();assert.equal(result,'đã xong');verify(doi);
  console.log('QC AC-7 tiến trình mới sau ngắt ngay sau ghi',result);
}
else assert.fail('Thiếu tên phép kiểm định');
