import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { mount } from '../view.mjs';

// Chỉ mô phỏng DOM và Storage cần cho các lệnh của view. Không kiểm CSS hay sự kiện trình duyệt.
const html = readFileSync(new URL('../index.html',import.meta.url),'utf8');
class Element {
  constructor(tag) { this.tag = tag; }
  children = [];
  value = '';
  text = '';
  set textContent(value) { this.children = []; this.text = value; }
  get textContent() { return this.text + this.children.map(c => c.textContent).join(''); }
  append(...els) { this.children.push(...els); }
  replaceChildren(...els) { this.children = els; this.text = ''; }
  setAttribute(name, value) { this[name] = value; }
  focus() {}
  showModal() { assert.ok(!this.open); this.open = true; }
  close() { this.open = false; }
  click() { assert.ok(!this.disabled); this.onclick(); }
}
function page() {
  const elements = {};
  for (const [markup,tag,id] of html.matchAll(/<(\w+)[^>]*\sid="([^"]+)"[^>]*>/g)) {
    assert.ok(!elements[id]);
    elements[id] = new Element(tag);
    elements[id].disabled = markup.includes(' disabled');
    elements[id].hidden = markup.includes(' hidden');
  }
  elements.main = new Element('main');
  elements.main.hidden = true;
  return {
    getElementById: id => elements[id],
    createElement: tag => new Element(tag),
    querySelector: name => elements[name]
  };
}
const doi = 'An (xóm Đồi)', ben = 'An (xóm Bến)';
function identity(card) {
  const [name,hint] = card.children.map(c => c.textContent);
  return hint.startsWith('Dấu hiệu · ') ? name + ' (' + hint.slice(11) + ')' : name;
}
const names = group => group.children.filter(c => c.className === 'person').map(identity);
const original = [['Mai',doi],['Cúc',ben],[doi,'Lá'],['Sơn','Lá']];
const replaced = [['Mai',doi],['Cúc',ben],[ben,'Lá'],['Sơn','Lá']];

function session() {
  const disk = {
    data:null, writes:0,
    setItem(key,value) {
      if (this.failWrite) throw Error('quota');
      this.writes++;
      this.data = value;
      this.key = key;
    },
    getItem(key) {
      if (this.failRead) throw Error('no read');
      if (this.key) assert.equal(key,this.key);
      return this.data;
    }
  };
  const location = {hash:''};
  const history = {replaceState(a,b,hash) { location.hash = hash; }};
  let doc;
  const el = id => doc.getElementById(id);
  const click = id => el(id).click();
  function reopen() {
    doc = page();
    mount(doc, {location, history, localStorage:disk});
  }
  reopen();
  function submit(fail) {
    assert.ok(el('editor').open && !el('submit').disabled);
    const data = disk.data;
    const writes = disk.writes;
    el('form').onsubmit({preventDefault(){}});
    if (fail) {
      assert.match(el('error').textContent,fail);
      assert.ok(el('editor').open);
      assert.equal(disk.data,data);
      assert.equal(disk.writes,writes);
    } else {
      assert.ok(!el('editor').open, el('error').textContent);
      assert.equal(disk.writes,writes+1);
    }
  }
  function add(name,mark='',fail) {
    click('add');
    el('name').value = name;
    el('mark').value = mark;
    submit(fail);
  }
  const directory = () => names(el('list'));
  function select(name) {
    const index = directory().indexOf(name);
    assert.notEqual(index,-1,name);
    el('list').children[index].click();
    assert.equal(identity(el('current')),name);
  }
  const branches = () => el('branches').children.filter(c => c.className === 'branch');
  const parentName = b => names(b)[0];
  const above = () => branches().map(parentName);
  const below = () => names(el('kids'));
  const via = parent => names(branches().find(b => parentName(b) === parent).children[1]);
  function candidate(name) {
    const index = directory().indexOf(name);
    assert.ok(index >= 0);
    const item = el('candidate').children[index+1];
    for (const piece of name.replace(')','').split(' (')) assert.ok(item.textContent.includes(piece));
    el('candidate').value = item.value;
    el('candidate').onchange();
  }
  function link(parent,child,fail) {
    select(child);
    click('link');
    candidate(parent);
    submit(fail);
    if (fail) click('cancel');
  }
  function modify(child,old,next) {
    select(child);
    const branch = branches().find(b => parentName(b) === old);
    const tools = branch.children.find(c => c.className === 'tools');
    tools.children.find(c => c.textContent === (next ? 'Thay' : 'Gỡ')).click();
    if (next) candidate(next);
  }
  function check(edges) {
    const people = directory();
    assert.deepEqual(people.slice().sort(),[...new Set(edges.flat())].sort());
    for (const name of people) {
      select(name);
      const expected = edges.filter(([,c]) => c === name).map(([p])=>p);
      assert.deepEqual(above().sort(),expected.sort());
      assert.deepEqual(below().sort(),edges.filter(([p])=>p === name).map(([,c])=>c).sort());
      for (const p of expected) {
        assert.deepEqual(via(p).sort(),edges.filter(([,c])=>c === p).map(([g])=>g).sort());
      }
    }
  }
  function setup(reverse = false, extraFirst = false) {
    for (const x of (reverse ? ['Bến','Đồi'] : ['Đồi','Bến'])) add('An','xóm ' + x);
    for (const p of ['Mai','Cúc','Lá','Sơn']) add(p);
    if (extraFirst) { add('Mơ'); link(doi,'Mơ'); }
    for (const edge of original) link(...edge);
  }
  return {disk,el,click,reopen,submit,add,select,above,below,via,directory,candidate,link,modify,check,setup};
}

test('AC-1 Sổ trắng, tên trống, trùng sau chuẩn hóa, hai An phân biệt được', () => {
  const s = session();
  assert.ok(!s.el('intro').hidden && !s.el('main').hidden);
  assert.match(html,/Chỉ dùng dữ liệu giả.*cục bộ/);
  s.add('   ','',/nhập tên/);
  s.click('cancel');
  s.add('An','xóm Đồi');
  s.add(' aN ',' XÓM ĐỒI ',/Trùng/);
  s.el('mark').value = 'xóm Bến';
  s.submit();
  s.add('<b>Khác</b>');
  assert.equal(s.el('title').textContent,'<b>Khác</b>');
  s.el('find').value='  AN ';
  s.el('find').oninput();
  assert.deepEqual(s.directory(),[doi,'aN (xóm Bến)']);
  for (const p of [doi,'aN (xóm Bến)']) {
    s.select(p);
    s.click('edit');
    assert.ok(p.includes(s.el('mark').value));
    s.click('cancel');
  }
});

test('AC-2 Dự kiến, đổi lựa chọn, hủy và tải lại trước xác nhận', () => {
  const s = session();
  s.setup();
  s.check(original);
  s.modify('Lá',doi,ben);
  assert.match(s.el('saved').textContent,/xóm Đồi.*Sơn/);
  assert.match(s.el('preview').textContent,/xóm Đồi.*xóm Bến.*Lá/);
  s.candidate('Mai');
  assert.match(s.el('preview').textContent,/xóm Đồi.*Mai.*Lá/);
  assert.doesNotMatch(s.el('preview').textContent,/xóm Bến/);
  s.click('cancel');
  s.check(original);
  s.modify('Lá',doi,ben);
  s.reopen();
  assert.equal(s.el('title').textContent,'Lá');
  s.check(original);
});

for (const reverse of [false,true]) {
  test('AC-3 DOI Thay, mở lại và tra mọi nhánh, đảo An = '+reverse, () => {
    const s = session();
    s.setup(reverse);
    s.modify('Lá',doi,ben);
    s.submit();
    s.check(replaced);
    s.reopen();
    s.check(replaced);
    s.select('Lá');
    const an = s.above().find(p=>p.startsWith('An'));
    const facts = {soNguoi:s.directory().length,phuHuynhAn:an.split('xóm ')[1].slice(0,-1),quaAn:s.via(an)[0]};
    for (const [name,key] of [[doi,'Doi'],[ben,'Ben'],['Sơn','Son']]) {
      s.select(name);
      facts[key+'CoLa'] = s.below().includes('Lá');
      if (name === doi) facts.DoiConMai = s.above().includes('Mai');
      if (name === ben) facts.BenConCuc = s.above().includes('Cúc');
    }
    console.log('DOI', JSON.stringify(facts));
  });

  test('AC-8 Giữ Mơ và Tre, nhập cạnh Mơ trước = '+reverse, () => {
    const s = session();
    s.setup(false,reverse);
    if (!reverse) { s.add('Mơ'); s.link(doi,'Mơ'); }
    s.add('Tre');
    s.link(ben,'Tre');
    s.modify('Lá',doi,ben);
    s.submit();
    const expected = [...replaced,[doi,'Mơ'],[ben,'Tre']];
    s.check(expected);
    s.reopen();
    s.check(expected);
  });
}

test('AC-4 THEM Từ chối vòng và chọn lại Mai', () => {
  const s = session();
  s.setup();
  s.link('Lá','Cúc');
  s.modify('Lá',doi,ben);
  s.submit(/vòng/);
  assert.deepEqual(s.above(),[doi,'Sơn']);
  s.reopen();
  s.check([...original,['Lá','Cúc']]);
  s.modify('Lá',doi,'Mai');
  s.submit();
  s.check([...original.filter(([p])=>p!==doi),['Lá','Cúc'],['Mai','Lá']]);
});

test('AC-5 Chặn tự nối, lặp, thứ ba, gỡ và thêm lại đúng một lần', () => {
  const s = session();
  s.setup();
  for (const [p,reason] of [['Lá',/chính mình/],['Sơn',/trùng/],['Cúc',/hai phụ huynh/]]) {
    s.link(p,'Lá',reason);
    s.check(original);
  }
  s.modify('Lá','Sơn');
  s.submit();
  s.reopen();
  s.select('Sơn');
  assert.deepEqual(s.below(),[]);
  s.select('Lá');
  assert.deepEqual(s.above(),[doi]);
  s.select('Sơn');
  s.click('linkChild');
  s.candidate('Lá');
  s.submit();
  s.link('Sơn','Lá',/trùng/);
  s.check(original);
});

test('AC-6 Chặn sửa trùng và bảo toàn người khi đổi tên', () => {
  const s = session();
  s.setup();
  s.modify('Lá',doi,ben);
  s.submit();
  s.add('Mơ');
  s.link(ben,'Mơ');
  s.select(ben);
  s.click('edit');
  s.el('mark').value=' xóm ĐỒI ';
  s.submit(/Trùng/);
  s.el('name').value='Bình';
  s.el('mark').value='xóm Bến';
  s.submit();
  s.reopen();
  s.check([...replaced,[ben,'Mơ']].map(pair=>pair.map(n=>n===ben?'Bình (xóm Bến)':n)));
});

test('AC-7 Lỗi ghi, đọc, định dạng và khôi phục', () => {
  const s = session();
  s.setup();
  s.disk.failWrite=true;
  s.modify('Lá',doi,ben);
  s.submit(/Chưa lưu/);
  assert.deepEqual(s.above(),[doi,'Sơn']);
  s.reopen();
  s.check(original);
  const backup=s.disk.data;
  for (const fault of ['read','parse','version']) {
    s.disk.failRead=fault==='read';
    s.disk.data=fault==='parse'?'[':fault==='version'?'{"version":42}':backup;
    s.reopen();
    assert.ok(s.el('add').disabled && !s.el('blocked').hidden && s.el('main').hidden);
  }
  s.disk.data=backup;
  s.disk.failWrite=false;
  s.reopen();
  s.check(original);
  s.modify('Lá',doi,ben);
  s.submit();
  s.reopen();
  s.check(replaced);
});

test('AC-9 Vòng ngoài ba đời, gỡ Na → Cúc rồi thay', () => {
  const s = session();
  s.setup();
  s.add('Na');
  s.link('Lá','Na');
  s.link('Na','Cúc');
  s.modify('Lá',doi,ben);
  s.submit(/vòng/);
  s.click('cancel');
  const before = [...original,['Lá','Na'],['Na','Cúc']];
  s.check(before);
  s.reopen();
  s.check(before);
  s.modify('Cúc','Na');
  s.submit();
  s.modify('Lá',doi,ben);
  s.submit();
  s.check([...replaced,['Lá','Na']]);
});
