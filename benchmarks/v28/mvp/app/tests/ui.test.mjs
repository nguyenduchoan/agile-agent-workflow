import {test} from 'node:test';
import assert from 'node:assert/strict';
import {get, open, storage} from './simulation.mjs';

function submit() { get('form').onsubmit({preventDefault(){}}); }
function success() {
  submit();
  assert.equal(get('editor').open,false,get('error').textContent);
  assert.match(get('status').textContent,/Đã lưu/);
}
function add(name,note='',year='') {
  get(get('welcome').hidden ? 'add':'start').onclick();
  get('name').value=name;
  get('note').value=note;
  get('year').value=year;
}
const names={M:'Mai',S:'Sơn',T:'Tú',B:'Bình',AD:'An',AT:'An'};
const notes={AD:'xóm Đông',AT:'xóm Tây'};
function code(node) {
  const [name,detail]=node.children[1].children.map(n=>n.textContent);
  const key=Object.keys(names).find(k=>name===names[k] &&
    detail===(notes[k] ? '1970 · '+notes[k] : 'Chưa rõ năm'));
  assert.ok(key,name+' / '+detail);
  return key;
}
const roster=()=>get('list').children;
const row=key=>roster().find(n=>code(n)===key);
const select=key=>row(key).onclick();
const nodes=id=>get(id).querySelectorAll('.node');
const codes=id=>nodes(id).map(code).sort();
function choose(key) {
  const option=get('select').children.find(n=>n.value===row(key).dataset.id);
  assert.ok(option.textContent.includes(names[key]));
  if (notes[key]) assert.ok(option.textContent.includes(notes[key]));
  get('select').value=option.value;
  get('select').onchange();
}
function link(parent,child) {
  select(child);
  get('parents').children.at(-1).children.at(-1).onclick();
  choose(parent);
}
function replace(child,parent,next) {
  select(child);
  const node=nodes('parents').find(n=>code(n)===parent);
  node.parentElement.children[1].children[next ? 0 : 1].onclick();
  if (next) choose(next);
}
async function setup(reverse=false,other=false) {
  await open();
  for (const key of ['M','S','T','B', ...(reverse ? ['AT','AD'] : ['AD','AT'])]) {
    add(names[key],notes[key],notes[key] ? '1970' : '');
    success();
  }
  for (const child of other ? ['S','M'] : ['M','S']) {
    link('AD',child); success();
  }
  link('B','M'); success();
  link('M','T'); success();
}

// Tự đọc nhãn hiển thị và hai chiều. Không dùng hàm tra của ứng dụng làm đáp án.
function observe() {
  const nguoi=roster().map(code).sort();
  select('M');
  const chaMeMai=codes('parents');
  select('AD');
  const conDong=codes('children');
  select('AT');
  const conTay=codes('children');
  select('S');
  const chaMeSon=codes('parents');
  select('T');
  const doiTrenTu=codes('grandparents'),chaMeTu=codes('parents');
  return {chaMeMai,conDong,conTay,doiTrenTu,chaMeSon,chaMeTu,nguoi};
}
const before={chaMeMai:['AD','B'],conDong:['M','S'],conTay:[],doiTrenTu:['AD','B'],
  chaMeSon:['AD'],chaMeTu:['M'],nguoi:['AD','AT','B','M','S','T']};
const after={...before,chaMeMai:['AT','B'],conDong:['S'],conTay:['M'],doiTrenTu:['AT','B']};
const alternate={...before,conDong:['M'],conTay:['S'],chaMeSon:['AT']};
function graph(expected) {
  const observed=observe();
  assert.deepEqual(observed,expected);
  const edges=[];
  for (const id of expected.nguoi) {
    select(id);
    for (const parent of codes('parents')) edges.push([parent,id]);
  }
  assert.deepEqual(edges.sort(),[
    ...expected.chaMeMai.map(p=>[p,'M']),...expected.chaMeSon.map(p=>[p,'S']),['M','T']
  ].sort());
  select('B');
  assert.deepEqual(codes('children'),['M']);
  return observed;
}
const reopen=()=>open(storage.raw);

test('AC-1 không tên, rồi Mai không năm và không có quan hệ',async()=>{
  await open();
  assert.equal(get('welcome').hidden,false);
  add('   '); submit();
  assert.match(get('error').textContent,/tên gọi/);
  assert.equal(storage.attempts,0);
  get('name').value='Mai'; success();
  await reopen();
  assert.deepEqual(roster().map(code),['M']);
  assert.deepEqual(codes('parents'),[]);
  assert.deepEqual(codes('children'),[]);
});

test('AC-2 phân biệt hai An, chặn bản sao và nối lặp',async()=>{
  await setup();
  graph(before);
  add(' AN ','xóm Tây','1970'); submit();
  assert.match(get('error').textContent,/phân biệt/);
  get('cancel').onclick();
  link('AD','M'); submit();
  assert.match(get('error').textContent,/Đã có/);
  assert.equal(storage.attempts,10);
  await reopen(); graph(before);
});

test('AC-3 và AC-4 cả hai thứ tự nhập, hai thứ tự nối và cả hai phiếu',async()=>{
  for (const reverse of [false,true]) for (const other of [false,true]) for (const child of ['M','S']) {
    await setup(reverse,other);
    replace(child,'AD','AT');
    assert.ok(get('target').textContent.includes(names[child]));
    assert.match(get('preview').textContent,/xóm Đông.*xóm Tây/);
    if (child==='M') assert.match(get('preview').textContent,/Bình/);
    success();
    assert.equal(storage.attempts,11);
    await reopen();
    const expected=child==='M' ? after : alternate;
    const actual=graph(expected);
    if (!reverse && !other && child==='M') console.log('DOI',JSON.stringify(actual));
    link('AT',child); submit();
    assert.match(get('error').textContent,/Đã có/);
    assert.equal(storage.attempts,0);
    get('cancel').onclick();
    graph(expected);
  }
});

test('AC-5 từ chối bốn lỗi riêng rẽ rồi cho đổi hợp lệ', async () => {
  await setup();
  for (const [attempt, reason] of [
    [() => link('M','M'),/chính mình/], [() => link('T','AD'),/vòng/],
    [() => replace('M','AD','T'),/vòng/], [() => replace('M','AD','B'),/Đã có/]
  ]) {
    const original = storage.raw;
    attempt(); submit();
    assert.match(get('error').textContent,reason);
    assert.equal(storage.raw,original);
    await reopen(); graph(before);
  }
  replace('M','AD','AT'); success();
  await reopen(); graph(after);
});

test('AC-6 lỗi đúng lần ghi, xem ngay, mở lại, khôi phục và thử lại', async () => {
  await setup();
  const original = storage.raw;
  replace('M','AD','AT');
  storage.failWrite = true;
  submit();
  assert.match(get('error').textContent, /Chưa lưu.*Mai.*xóm Đông/);
  assert.equal(storage.raw,original);
  assert.equal(storage.attempts,11);
  assert.equal(storage.writes,10);
  assert.deepEqual(codes('parents'),['AD','B']);
  get('cancel').onclick();
  graph(before);
  await reopen(); graph(before);
  replace('M','AD','AT'); success();
  await reopen(); graph(after);
});

test('AC-7 hủy, ngắt trước và sau ghi, khóa khi đọc lỗi, phát hiện bản thay đổi', async () => {
  await setup();
  replace('M','AD','AT'); get('cancel').onclick();
  assert.equal(storage.attempts,10);
  await reopen(); graph(before);
  replace('M','AD','AT');
  await reopen(); graph(before);
  replace('M','AD','AT'); submit();
  await reopen(); graph(after);
  storage.failRead = true;
  get('retry').onclick();
  assert.equal(get('workspace').hidden,true);
  assert.equal(get('blocked').hidden,false);
  assert.equal(storage.attempts,0);
  storage.failRead = false; get('retry').onclick();
  graph(after);
  replace('M','AT','AD');
  storage.failRead = true; submit();
  assert.equal(get('workspace').hidden,true);
  assert.equal(storage.attempts,0);
  storage.failRead = false; get('retry').onclick();
  graph(after);
  replace('M','AT','AD');
  storage.raw += ' '; submit();
  assert.match(get('error').textContent,/đã thay đổi/);
  assert.equal(storage.attempts,0);
  await open('{');
  assert.equal(get('blocked').hidden,false);
  assert.equal(storage.attempts,0);
});

test('AC-8 sửa tên không đổi mã, gỡ đúng một cặp rồi nối lại', async () => {
  await setup();
  const originalId = row('S').dataset.id;
  select('S'); get('edit').onclick();
  get('name').value = 'Sơn Hải'; success();
  names.S = 'Sơn Hải';
  assert.equal(row('S').dataset.id,originalId);
  graph(before);
  replace('S','AD',null); success();
  await reopen();
  graph({...before, conDong:['M'],chaMeSon:[]});
  link('AD','S'); success();
  await reopen();
  assert.equal(row('S').dataset.id,originalId);
  graph(before);
  names.S = 'Sơn';
});
