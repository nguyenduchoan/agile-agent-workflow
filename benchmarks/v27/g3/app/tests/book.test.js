"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const { readBook, findByName } = require("../book.js");

test("AC-3, AC-4 · Thay và bổ sung trên các bản trùng nhãn, không dựa vào thứ tự", () => {
  function load(parents) {
    return readBook(`@x
M|Mai|Phố|A
N|Nam|Sân|${parents}
B|Vinh|1960 Bến|H
A|Vinh|1960 Đồi|L
D|Diệp|Làng
H|Huệ|Hồ
L|Lan|Vườn`).people;
  }
  const before = load("A,D");
  const after = load("D,B");
  const more = load("D,B,A");

  assert.deepEqual(before.get("A").children, ["M", "N"]);
  assert.deepEqual(before.get("B").children, []);
  assert.deepEqual(after.get("A").children, ["M"]);
  assert.deepEqual(after.get("B").children, ["N"]);
  assert.deepEqual(after.get("N").parents, ["B", "D"]);
  assert.deepEqual(more.get("N").parents, ["A", "B", "D"]);
  assert.deepEqual(more.get("A").children, ["M", "N"]);
  for (const people of [before, after, more]) {
    assert.deepEqual(people.get("D").children, ["N"]);
    assert.deepEqual(people.get("M").parents, ["A"]);
  }
});

test("AC-1, AC-5 · Thiếu dữ liệu hoặc sai dấu phân cột", () => {
  for (const [input, message] of [
    ["", /Dòng 1.*nhãn/],
    ["@t1\n  ", /Dòng 2.*ít nhất/],
    ["@x|y\nA|An|Bờ", /Dòng 1.*nhãn/],
    ["@t\nS,1|Sen|Đồi", /Dòng 2.*phẩy/],
    ["@t\nS|Sen|Đồi||", /Dòng 2.*Thừa cột/],
    ["@t\nA|An|Bờ\nS|Sen|Đồi|A,", /Dòng 3.*Thiếu mã phụ huynh/]
  ]) assert.throws(() => readBook(input), message);
});

test("AC-2, AC-5 · Phân biệt dạng mã, giữ dấu, nhận NFC và khoảng trắng", () => {
  const book = readBook("  @ t2\r\n 01 |Hà My | Bến | 1, a, A\r\n1|Ha My|Bến\nA|An|Đồi\na|An|Bờ\n");
  assert.equal(book.label, "t2");
  assert.deepEqual(book.people.get("01").parents, ["1", "A", "a"]);
  assert.deepEqual(findByName(book, " HA\u0300    MY ").map(p => p.id), ["01"]);
  assert.deepEqual(findByName(book, "ha").map(p => p.id), ["1"]);
  assert.throws(() => readBook("@t\nA|An Bình|Cầu Tre\nB|an    bình|CẦU   TRE"), /Trùng tên và dấu hiệu/);
  assert.throws(() => readBook("@t\nÂ|An|Cầu\nA\u0302|Anh|Biển"), /Trùng mã/);
});

test("AC-3, AC-5 · Tổ tiên chung hợp lệ, chỉ đúng dòng có vòng ở nhánh khác", () => {
  const full = "@t\nC|Châu|Sen|A,B\nA|An|Vườn|G\nB|Bình|Bến|G\nG|Giang|Đồi";
  assert.deepEqual(readBook(full).people.get("G").children, ["A", "B"]);
  assert.throws(() => readBook(full + "\nU|Uy|Xóm|X\nX|Xuân|Hồ|Y\nY|Yên|Cầu|X"),
    /Dòng [78].*vòng tổ tiên.*mã [XY]/);
});
