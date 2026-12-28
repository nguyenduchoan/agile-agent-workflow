"use strict";

// Mô phỏng đúng các thao tác DOM mà viewer.js dùng, không mô phỏng bố cục
// hoặc khả năng tương tác của trình duyệt.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const read = file => fs.readFileSync(path.join(__dirname, "..", file), "utf8");

class Element extends EventTarget {
  constructor(tag) {
    super();
    this.tagName = tag.toUpperCase();
    this.value = "";
    this.hidden = false;
    this.disabled = false;
    this.children = [];
    this.attributes = new Map();
    this.classList = new Set();
    this.classList.remove = this.classList.delete;
  }
  setAttribute(key, value) { this.attributes.set(key, value); }
  removeAttribute(key) { this.attributes.delete(key); }
  append(...items) { this.children.push(...items); }
  replaceChildren(...items) { this.children = items; }
  get firstChild() { return this.children[0]; }
  set textContent(text) { this.replaceChildren(text); }
  get textContent() { return this.children.map(c => c.textContent ?? c).join(""); }
  click() { this.dispatchEvent(new Event("click")); }
  focus() {}
  select() {}
  scrollIntoView() {}
}

function openPage() {
  const html = read("index.html");
  const nodes = new Map();
  for (const [tag, type, id] of html.matchAll(/<(\w+)\b[^>]*\bid="([^"]+)"[^>]*>/g)) {
    if (nodes.has(id)) throw new Error("Trùng id " + id);
    const node = new Element(type);
    node.hidden = /\shidden\b/.test(tag);
    node.disabled = /\sdisabled\b/.test(tag);
    nodes.set(id, node);
  }
  const get = id => {
    if (!nodes.has(id)) throw new Error("Thiếu id " + id);
    return nodes.get(id);
  };
  const window = new EventTarget();
  const document = {getElementById: get, createElement: type => new Element(type)};
  const context = vm.createContext({window, document});
  for (const [, src] of html.matchAll(/<script src="([\w.-]+)" defer>/g)) {
    vm.runInContext(read(src), context, {filename: src});
  }
  window.dispatchEvent(new Event("pageshow"));

  function input(id, text) {
    if (get(id).disabled) throw new Error("Ô nhập đang bị khóa");
    get(id).value = text;
    get(id).dispatchEvent(new Event("input"));
  }
  return {get, input, window, html};
}
module.exports = {openPage};
