// Mô phỏng phần DOM tối thiểu. Không kiểm bố cục hoặc cơ chế lưu thật của trình duyệt.
import {readFileSync} from 'node:fs';
class Element {
  constructor(tag, text='', value='') {
    Object.assign(this,{tag,text,value,children:[],dataset:{},hidden:false});
  }
  append(...nodes) {
    for (const node of nodes) {
      this.children.push(node);
      node.parentElement = this;
    }
  }
  add(...nodes) { this.append(...nodes); }
  replaceChildren(...nodes) { this.children=[]; this.text=''; this.append(...nodes); }
  set textContent(s) { this.children=[]; this.text=String(s); }
  get textContent() { return this.text + this.children.map(n=>n.textContent).join(''); }
  setAttribute(key, value) { this[key]=value; }
  querySelectorAll(selector) {
    return this.children.flatMap(n => [
      ...(selector === '.'+n.className ? [n] : []), ...n.querySelectorAll(selector)
    ]);
  }
  getBoundingClientRect() { return {width:100,left:0,top:0,bottom:10}; }
  reset() { for (const id of ['name','note','year','select']) get(id).value=''; }
  focus() {}
  close() { this.open=false; }
  showModal() { this.open=true; }
}
const html=readFileSync(new URL('../index.html',import.meta.url),'utf8');
let elements;
export function get(id) {
  const node=elements.get(id) || elements.get('generations').children.find(n=>n.id===id);
  if (!node) throw Error('Thiếu phần tử '+id);
  return node;
}
export const storage={
  getItem() {
    if (this.failRead) throw Error('Từ chối đọc');
    return this.raw;
  },
  setItem(key, value) {
    this.attempts++;
    if (this.failWrite) throw Error('Hết chỗ ghi');
    this.raw=value;
    this.writes++;
  }
};
export async function open(raw=null) {
  elements=new Map(Array.from(html.matchAll(/<(\w+)[^>]*\sid="([a-z]+)"/g),
    ([,tag,id])=>[id,new Element(tag)]));
  Object.assign(storage,{raw,failRead:false,failWrite:false,writes:0,attempts:0});
  const events={};
  Object.defineProperty(globalThis,'localStorage',{value:storage,configurable:true});
  Object.assign(globalThis,{
    document:{getElementById:get,createElement:tag=>new Element(tag),
      createElementNS:(_,tag)=>new Element(tag)},
    window:{addEventListener:(type,callback)=>{ events[type]=callback; }},
    ResizeObserver:class {observe() {}},
    Option:class extends Element {constructor(text,value) {super('option',text,value);}},
    matchMedia:()=>({matches:false})
  });
  await import('../app.mjs?'+crypto.randomUUID());
  events.pageshow();
}
