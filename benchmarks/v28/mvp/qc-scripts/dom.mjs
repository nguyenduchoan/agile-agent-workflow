// Mô phỏng tối thiểu riêng của QC. Không tính hình học, focus hoặc sự kiện con trỏ.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../../../app/index.html',import.meta.url), 'utf8');
export const key = 'so-gia-pha.v1';
export const disk = globalThis.localStorage;
const fields = ['name','year','note','select'];
let nodes;
export const walk = n => [n,...n.children.flatMap(walk)];
export function get(id) {
  const found = nodes.get(id) || walk(nodes.get('generations')).find(n => n.id === id);
  assert.ok(found, 'Thiếu ' + id);
  return found;
}
class Node {
  constructor(tag,text='',value='') {
    Object.assign(this, {tag,txt:text,value,children:[],dataset:{},hidden:false,open:false,attr:{}});
  }
  append(...kids) { for (const c of kids) {this.children.push(c);c.parentElement=this;} }
  add(c) { this.append(c); }
  replaceChildren(...kids){ this.children=[];this.txt='';this.append(...kids); }
  set textContent(value) {this.replaceChildren();this.txt=String(value);}
  get textContent() {return this.txt+this.children.map(c=>c.textContent).join('');}
  setAttribute(k,v) {this.attr[k]=v;}
  querySelectorAll(q){return walk(this).filter(n=>'.'+n.className===q);}
  getBoundingClientRect(){return {left:0,width:8,bottom:4,top:1};}
  reset(){fields.forEach(id=>{get(id).value='';});}
  showModal(){this.open=true;}
  close(){this.open=false;}
  focus(){}
}
export const faults={};
export const log=[];
export function raw(){return disk.getItem(key);}
let seq=0;
export async function load() {
  nodes=new Map;
  for(const [,tag,prefix,id,suffix] of html.matchAll(/<(\w+)([^>]*?)\sid="([^"]+)"([^>]*)>/gu)){
    assert.ok(!nodes.has(id));
    const el=new Node(tag);
    el.id=id;el.hidden=/\bhidden\b/u.test(prefix+suffix);nodes.set(id,el);
  }
  let onShow;
  const storage={
    getItem(k){assert.equal(k,key);if(faults.read)throw Error('Mất quyền đọc');return raw();},
    setItem(k,v){
      assert.equal(k,key);log.push({attempt:v,old:raw()});
      if(faults.write)throw new DOMException('Từ chối ghi','QuotaExceededError');
      disk.setItem(k,v);
      if(faults.stop)process.exit(0);
    }
  };
  Object.defineProperty(globalThis,'localStorage',{value:storage,configurable:true});
  Object.assign(globalThis,{
    document:{getElementById:get,createElement:t=>new Node(t),createElementNS:(_,t)=>new Node(t)},
    window:{addEventListener:(ev,fn)=>{if(ev==='pageshow')onShow=fn;}},
    ResizeObserver:class{observe(){}},
    Option:class extends Node{constructor(label,value){super('option',label,value);}},
    matchMedia:()=>({matches:false})
  });
  await import('../../../app/app.mjs?qc='+(++seq));
  onShow();
}
export function checkIntro(){
  assert.match(html,/Bản thử cục bộ/);
  assert.match(html,/Chỉ nhập dữ liệu giả/);
  assert.match(html,/id="start"[^>]*>.*Thêm người đầu tiên/);
  assert.equal(get('workspace').hidden,false);
  assert.equal(get('welcome').hidden,false);
  assert.equal(get('book').hidden,true);
}
