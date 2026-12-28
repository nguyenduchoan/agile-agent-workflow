"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const {openPage} = require("./dom.js");

const people = {
  L: ["Lan", "Vườn"], H: ["Huệ", "Hồ"], D: ["Diệp", "Làng"],
  A: ["Vinh", "1960 Đồi"], B: ["Vinh", "1960 Bến"],
  N: ["Nam", "Sân"], M: ["Mai", "Phố"], S: ["Sen", "Đồi"]
};
const rows = [
  "L|Lan|Vườn", "H|Huệ|Hồ", "D|Diệp|Làng", "A|Vinh|1960 Đồi|L",
  "B|Vinh|1960 Bến|H", "N|Nam|Sân|A,D", "M|Mai|Phố|A"
];
const v1 = "@v1\n" + rows.join("\n");
const v2 = "@v2\n" + [...rows].reverse().join("\n").replace("|A,D", "|B,D");
const v3 = v1.replace("@v1", "@v3").replace("|A,D", "|A,B,D");
const v4 = v2.replace("@v2", "@v4").replace("|B,D", "|D").replace("B|Vinh", "B|Bình");
const v5 = v4.replace("@v4", "@v5").replace("Sân|D", "Sân|B,D");

function cards(container) {
  return container.children.filter(node => node.tagName === "BUTTON");
}
function codes(container) {
  return cards(container).map(button => button.firstChild.textContent).sort();
}
function identity(card) {
  const [code, info] = card.children;
  return [code.textContent, ...info.children.map(span => span.textContent)];
}
function session(known = people) {
  const {get, input, window, html} = openPage();
  function open(text) {
    input("source", text);
    get("open").click();
    assert.equal(get("error").textContent, "");
    for (const id of ["branch", "catalog"]) assert.equal(get(id).hidden, false);
    assert.equal(get("version").textContent, text.split("\n")[0].slice(1));
  }
  function search(name, expected) {
    input("query", name);
    assert.equal(get("family").hidden, true);
    assert.deepEqual(codes(get("results")), expected);
  }
  function visit(group, id) {
    const button = cards(get(group)).find(b => b.firstChild.textContent === id);
    assert.ok(button, `Thiếu nút ${id} trong ${group}`);
    assert.deepEqual(identity(button), [id, ...known[id]]);
    button.click();
    assert.equal(get("family").hidden, false);
    assert.deepEqual(identity(get("person")), identity(button));
    for (const group of ["parents", "children"]) {
      for (const link of cards(get(group))) {
        const key = link.firstChild.textContent;
        assert.deepEqual(identity(link), [key, ...known[key]]);
      }
    }
    return identity(get("person"))[0];
  }
  return {get, input, window, html, open, visit, search};
}

test("AC-1 · Trang trống, bản thiếu nhãn và tự nhập người đầu tiên", () => {
  const {html, get, open, search, visit} = session();
  for (const text of ["Chỉ dùng dữ liệu giả", "Trang không lưu", "tự lưu", "Cách lập bản chép"]) {
    assert.ok(html.includes(text));
  }
  assert.equal(get("source").value, "");
  get("open").click();
  assert.match(get("error").textContent, /Dòng 1.*nhãn/);
  assert.equal(get("query").disabled, true);
  open("@t1\nS|Sen|Đồi");
  search("Sen", ["S"]);
  visit("results", "S");
  assert.match(get("parents").textContent, /Chưa ghi nhận phụ huynh/);
});

test("AC-2, AC-3 · Hai Vinh, tìm lại sau khi trượt và kiểm đường đi sau đính chính", () => {
  const {open, get, search, visit} = session();
  function observe() {
    search("Nam", ["N"]);
    visit("results", "N");
    const ban = get("version").textContent;
    const phuHuynhN = codes(get("parents"));
    const via = cards(get("parents")).find(link => identity(link)[1] === "Vinh");
    const vinh = visit("parents", identity(via)[0]);
    const quaVinh = visit("parents", codes(get("parents"))[0]);
    visit("children", vinh);
    visit("children", "N");
    search("Vinh", ["A", "B"]);
    visit("results", "A");
    const conA = codes(get("children"));
    assert.deepEqual(codes(get("parents")), ["L"]);
    visit("results", "B");
    const conB = codes(get("children"));
    assert.deepEqual(codes(get("parents")), ["H"]);
    search("Mai", ["M"]);
    visit("results", "M");
    const phuHuynhM = codes(get("parents"));
    visit("parents", "A");
    visit("parents", "L");
    return {ban, phuHuynhN, conA, conB, quaVinh, phuHuynhM};
  }
  open(v1);
  assert.deepEqual(observe(), {
    ban: "v1", phuHuynhN: ["A","D"], conA: ["M","N"], conB: [], quaVinh: "L", phuHuynhM: ["A"]
  });
  search("Quế", []);
  assert.match(get("count").textContent, /Không có kết quả/);
  search("Nam", ["N"]);
  visit("results", "N");
  open(v2);
  const actual = observe();
  console.log("DOI (DOM mô phỏng)", JSON.stringify(actual));
  assert.deepEqual(actual, {
    ban: "v2", phuHuynhN: ["B","D"], conA: ["M"], conB: ["N"], quaVinh: "H", phuHuynhM: ["A"]
  });
});

test("AC-4 · Bổ sung rồi mở lại, không nhân đôi mối quan hệ", () => {
  const {get, open, visit} = session();
  open(v1);
  open(v3);
  get("open").click();
  visit("results", "N");
  assert.deepEqual(codes(get("parents")), ["A","B","D"]);
  for (const id of ["A", "B", "D"]) {
    visit("parents", id);
    assert.deepEqual(codes(get("children")), id === "A" ? ["M", "N"] : ["N"]);
    if (id !== "D") {
      visit("parents", id === "A" ? "L" : "H");
      visit("children", id);
    }
    visit("children", "N");
  }
});

test("AC-5 · Sửa là bỏ kết quả, báo lỗi từng bản thay, sửa xong tra lại", () => {
  const {get, input, open, visit} = session();
  for (const [bad, reason] of [
    [v1.slice(4), /nhãn/],
    [v1.replace("H|", "|"), /Thiếu mã người/],
    [v1.replace("Huệ", ""), /Thiếu tên/],
    [v1.replace("Hồ", ""), /Thiếu dấu hiệu/],
    [v1.replace("H|", "L|"), /Trùng mã người/],
    [v1.replace("Bến", "Đồi"), /Trùng tên và dấu hiệu/],
    [v1.replace("A,D", "A,D,A"), /Lặp mã phụ huynh/],
    [v1.replace("A,D", "A,X"), /mã phụ huynh X/],
    [v1.replace("A,D", "A,N"), /tự nối/],
    [v1.replace("Vườn", "Vườn|N"), /vòng tổ tiên/],
    [v1 + "\nX|Xuân|Cầu|Y\nY|Yên|Bờ|X", /vòng tổ tiên/]
  ]) {
    open(v1);
    visit("results", "N");
    const stale = cards(get("parents"))[0];
    input("source", bad);
    stale.click();
    for (const id of ["branch", "family", "catalog"]) assert.equal(get(id).hidden, true);
    for (const id of ["version", "results", "person", "parents", "children"]) {
      assert.equal(get(id).textContent, "");
    }
    assert.equal(get("query").disabled, true);
    get("open").click();
    assert.equal(get("error").hidden, false);
    assert.match(get("error").textContent, /^Dòng \d+/);
    assert.match(get("error").textContent, reason);
    assert.equal(get("source").value, bad);
    assert.equal(get("status").textContent, "Bản nháp chưa mở");
    assert.equal(get("query").disabled, true);
    assert.equal(get("branch").hidden, true);
  }
  open(v2);
  visit("results", "N");
  assert.deepEqual(codes(get("parents")), ["B","D"]);
  visit("parents", "B");
  visit("parents", "H");
});

test("AC-6 · Phiên mới và phục hồi ô dán, thứ tự hai Vinh thay đổi", () => {
  const initial = session();
  initial.open(v2);
  initial.input("source", "@v9\nB|Bì");
  initial.window.dispatchEvent(new Event("pagehide"));
  assert.equal(initial.get("source").value, "");
  const {get, open, visit, window} = session();
  assert.equal(get("source").value, "");
  get("source").value = "Nháp dở";
  window.dispatchEvent(new Event("pageshow"));
  assert.equal(get("source").value, "");
  assert.equal(get("query").disabled, true);
  const swapped = v2.replace(rows[4] + "\n" + rows[3], rows[3] + "\n" + rows[4]);
  assert.notEqual(swapped, v2);
  for (const text of [v2, swapped]) {
    open(text);
    visit("results", "N");
    visit("parents", "B");
    visit("parents", "H");
  }
});

test("AC-7 · Rút cạnh, đổi tên, phục hồi và bảo toàn nhánh Mai", () => {
  const known = {...people};
  const {open, get, search, visit} = session(known);
  open(v2);
  visit("results", "B");
  known.B = ["Bình", "1960 Bến"];
  for (const text of [v4, v5]) {
    open(text);
    visit("results", "N");
    assert.deepEqual(codes(get("parents")), text === v4 ? ["D"] : ["B", "D"]);
    search("Vinh", ["A"]);
    search("Bình", ["B"]);
    visit("results", "B");
    assert.deepEqual(codes(get("parents")), ["H"]);
    if (text === v4) assert.match(get("children").textContent, /Chưa ghi nhận con/);
    else visit("children", "N");
    search("Mai", ["M"]);
    visit("results", "M");
    visit("parents", "A");
    assert.deepEqual(codes(get("children")), ["M"]);
  }
});
