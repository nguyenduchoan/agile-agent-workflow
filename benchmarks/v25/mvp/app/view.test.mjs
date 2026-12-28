// Exercises the real event handlers against a small DOM stand-in. This cannot
// check browser layout, native dialogs, focus management or storage durability.
import test from "node:test";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { KEY } from "./public/storage.mjs";

const html = readFileSync(new URL("public/index.html", import.meta.url), "utf8");
let revision = 0;
let nodes;

class Element {
  children = [];
  value = "";
  textContent = "";
  set id(key) { nodes[key] = this; }
  append(...items) { this.children.push(...items); }
  replaceChildren() { this.children = []; }
  get childElementCount() { return this.children.length; }
  setAttribute(key, value) { this[key] = value; }
  close() { this.open = false; }
  showModal() { this.open = true; }
  focus() {}
  select() {}
}

const $ = id => nodes[id];
const store = () => ({
  raw: null,
  getItem(key) { assert.equal(key, KEY); return this.raw; },
  setItem(key, value) { assert.equal(key, KEY); this.raw = value; }
});

async function reopen(storage) {
  nodes = {};
  for (const [tag, id] of html.matchAll(/<[^>]+\bid="(\w+)"[^>]*>/g)) {
    assert.ok(!nodes[id]);
    const element = new Element();
    element.id = id;
    element.hidden = tag.includes(" hidden");
  }
  globalThis.document = { getElementById: $, createElement: () => new Element() };
  globalThis.window = { localStorage: storage };
  await import("./public/main.mjs?reload=" + ++revision);
}

function submit(error) {
  $("form").onsubmit({ preventDefault() {} });
  assert.equal($("popup").open, !!error);
  if (error) {
    assert.equal($("error").hidden, false);
    assert.match($("error").textContent, error);
    assert.equal($("status").hidden, true);
  } else {
    assert.equal($("status").hidden, false);
  }
}

function create(name, hint = "", error) {
  ($("start").hidden ? $("create") : $("first")).onclick();
  $("fullName").value = name;
  $("sign").value = hint;
  submit(error);
}
function edit(name, error) {
  $("edit").onclick();
  $("fullName").value = name;
  submit(error);
}
function link(parent, child, error) {
  $("link").onclick();
  $("parent").value = parent;
  $("child").value = child;
  $("parent").onchange();
  $("child").onchange();
  submit(error);
}
function lookup(id) {
  $("lookup").value = id;
  $("lookup").onchange();
  assert.equal($("code").textContent, "Mã " + id);
}
function checkSide(group, ids) {
  const children = $(group).children;
  if (!ids.length) {
    assert.equal(children.length, 1);
    assert.equal(children[0].textContent, "Chưa ghi nhận");
  } else {
    const codes = children.map(row => row.children[0].children[1].textContent.split(" · ")[0]);
    assert.deepEqual(codes.sort(), ids.map(id => "Mã " + id).sort());
  }
}
function compare(expected, size = 5) {
  assert.equal($("people").children.length, size);
  for (let i = 1; i <= size; i++) {
    const id = "0" + i;
    lookup(id);
    checkSide("parents", expected.filter(edge => edge[1] === id).map(edge => edge[0]));
    checkSide("children", expected.filter(edge => edge[0] === id).map(edge => edge[1]));
  }
}

test("AC-1, AC-2 · Trạng thái mới, tên trắng, sửa đúng mã và phân biệt ở mỗi ô chọn", async () => {
  const storage = store();
  await reopen(storage);
  assert.equal($("start").hidden, false);
  for (const text of ["Bản thử cục bộ", "dữ liệu giả", "một thẻ", "mất sổ"]) assert.ok(html.includes(text));
  create("    ", "", /họ và tên/);
  assert.equal(storage.raw, null);
  $("cancel").onclick();
  create("  Thu  ");
  await reopen(storage);
  compare([], 1);
  assert.equal($("name").textContent, "Thu");
  create("An", "Đông");
  create("An", "Tây");
  $("link").onclick();
  for (const side of ["parent", "child"]) {
    assert.deepEqual($(side).children.slice(2).map(node => node.textContent),
      ["Mã 02 · An · Đông", "Mã 03 · An · Tây"]);
  }
  $("cancel").onclick();
  $("filter").value = "dong";
  $("filter").oninput();
  assert.equal($("people").children.length, 1);
  $("people").children[0].onclick();
  assert.equal($("code").textContent, "Mã 02");
  const before = storage.raw;
  edit("   ", /họ và tên/);
  assert.equal(storage.raw, before);
  assert.equal($("name").textContent, "An");
  $("fullName").value = "  An Khê ";
  submit();
  await reopen(storage);
  lookup("02");
  assert.equal($("name").textContent, "An Khê");
  assert.equal($("hint").textContent, "Đông");
  edit("An");
  lookup("03");
  assert.equal($("name").textContent, "An");
  assert.equal($("hint").textContent, "Tây");
});

async function branch() {
  const storage = store();
  await reopen(storage);
  create("Thu");
  create("An", "Đông");
  create("An", "Tây");
  create("Bình");
  create("Chi");
  link("01", "02");
  link("02", "04");
  link("02", "05");
  await reopen(storage);
  return storage;
}
const original = [["01","02"], ["02","04"], ["02","05"]];

test("AC-3, AC-4 · Lần lên xuống, đổi tên, gỡ, mở lại, nối đúng người trùng tên", async () => {
  const storage = await branch();
  compare(original);
  lookup("04");
  for (const code of ["02", "01"]) {
    $("parents").children[0].children[0].onclick();
    assert.equal($("code").textContent, "Mã " + code);
  }
  $("children").children[0].children[0].onclick();
  assert.equal($("hint").textContent, "Đông");
  checkSide("children", ["04", "05"]);
  const before = storage.raw;
  link("02", "04", /đã có/);
  assert.equal(storage.raw, before);
  $("cancel").onclick();
  lookup("05");
  edit("Mai");
  await reopen(storage);
  compare(original);
  lookup("02");
  assert.equal($("children").children[1].children[0].children[0].textContent, "Mai");
  lookup("05");
  edit("Chi");
  lookup("04");
  $("parents").children[0].children[1].onclick();
  assert.deepEqual($("fields").children.map(node => node.textContent),
    ["Cha/mẹ", "Mã 02 · An · Đông", "Con", "Mã 04 · Bình"]);
  submit();
  await reopen(storage);
  const remaining = [["01","02"],["02","05"]];
  compare(remaining);
  link("03","04");
  await reopen(storage);
  compare([...remaining,["03","04"]]);
});

test("AC-5 · Từ chối vòng, cho phép hai lối đến Thu", async () => {
  const storage = await branch();
  for (const [id, reason] of [["01", /chính mình/], ["04", /vòng/]]) {
    const before = storage.raw;
    link(id, "01", reason);
    assert.equal(storage.raw, before);
    await reopen(storage);
    compare(original);
  }
  link("01","03");
  link("03","04");
  await reopen(storage);
  compare([...original,["01","03"],["03","04"]]);
});

test("AC-6 · Lỗi ghi đúng một lần gỡ, thử lại sau khi mở lại", async () => {
  const storage = store();
  await reopen(storage);
  create("An", "Đông");
  create("Bình");
  link("01","02");
  const before = storage.raw;
  const write = storage.setItem;
  storage.setItem = () => { storage.setItem = write; throw Error("Hết dung lượng"); };
  $("children").children[0].children[1].onclick();
  submit(/Chưa lưu/);
  assert.equal(storage.raw, before);
  $("cancel").onclick();
  compare([["01","02"]], 2);
  await reopen(storage);
  compare([["01","02"]], 2);
  $("parents").children[0].children[1].onclick();
  submit();
  await reopen(storage);
  compare([], 2);
});

test("Chặn ghi khi sổ lỗi và hiển thị nguyên văn nội dung có dấu ngoặc nhọn", async () => {
  const storage = store();
  storage.raw = "{";
  await reopen(storage);
  assert.equal($("fatal").hidden, false);
  assert.equal($("start").hidden, true);
  assert.equal($("desk").hidden, true);
  assert.equal(storage.raw, "{");
  await reopen(store());
  create("<b>Thu</b>");
  assert.equal($("name").textContent, "<b>Thu</b>");
});
