import test from "node:test";
import assert from "node:assert/strict";
import { add, rename, connect, disconnect, relatives } from "./public/family.mjs";
import { openBook } from "./public/storage.mjs";

function fixture() {
  let raw = null;
  const storage = {
    getItem() { return raw; },
    setItem(_, value) { raw = value; },
  };
  const { save } = openBook(storage);
  for (const [name, hint] of [["Thu"], ["An", "Đông"], ["An", "Tây"], ["Bình"], ["Chi"]]) {
    save(add, name, hint);
  }
  save(connect, "01", "02");
  save(connect, "02", "04");
  save(connect, "02", "05");
  return storage;
}

test("AC-4 · Gỡ một cặp, mở lại, chuyển nhánh giữa hai người trùng tên", () => {
  const storage = fixture();
  const book = openBook(storage);
  const original = book.data;
  book.save(disconnect, "02", "04");
  const next = openBook(storage);
  assert.deepEqual(next.data.people, original.people);
  assert.deepEqual(next.data.links, [
    { parent: "01", child: "02" }, { parent: "02", child: "05" }
  ]);
  next.save(connect, "03", "04");
  const after = openBook(storage).data;
  assert.deepEqual(relatives(after, "04").parents, [original.people[2]]);
  assert.deepEqual(relatives(after, "02").children, [original.people[4]]);
  assert.deepEqual(relatives(after, "03").children, [original.people[3]]);
});

test("AC-6 · Lỗi ghi không được thay bản đang tra, kể cả khi nối sau gỡ", () => {
  const storage = fixture();
  const book = openBook(storage);
  const before = book.data;
  const write = storage.setItem;
  storage.setItem = () => { throw Error("Lỗi ghi giả lập"); };
  assert.throws(() => book.save(disconnect, "02", "04"), /Chưa lưu/);
  assert.deepEqual(book.data, before);
  assert.deepEqual(openBook(storage).data, before);
  storage.setItem = write;
  book.save(disconnect, "02", "04");
  const detached = book.data;
  storage.setItem = () => { throw Error("Lỗi ghi giả lập"); };
  for (const attempt of [[connect, "03", "04"], [rename, "04", "Lan"], [add, "Lan"]]) {
    assert.throws(() => book.save(...attempt), /Chưa lưu/);
    assert.deepEqual(book.data, detached);
    assert.deepEqual(openBook(storage).data, detached);
  }
  assert.deepEqual(relatives(detached, "04").parents, []);
});

test("AC-5 · Hội tụ hợp lệ, cấm vòng dài và mã không tồn tại", () => {
  const book = openBook(fixture());
  book.save(connect, "03", "04");
  book.save(connect, "01", "03");
  book.save(connect, "04", "05");
  assert.throws(() => book.save(connect, "05", "01"), /vòng/);
  assert.throws(() => book.save(connect, "01", "01"), /chính mình/);
  assert.throws(() => book.save(connect, "99", "01"), /hồ sơ/);
  assert.throws(() => book.save(disconnect, "04", "02"), /liên kết/);
  assert.equal(book.data.links.length, 6);
});

test("Sổ bị hỏng hay không đọc được phải dừng, không tự thay bằng sổ trắng", () => {
  const data = openBook(fixture()).data;
  for (const raw of ["", "{}", "{", "null", '{"people":[],"links":[]}',
      JSON.stringify({ ...data, people: data.people.slice(1) }),
      JSON.stringify({ ...data, links: [...data.links, data.links[0]] }),
      JSON.stringify({ ...data, links: [...data.links, {parent:"05",child:"01"}] }),
      JSON.stringify({ ...data, links: [{parent:"99",child:"01"}] })]) {
    assert.throws(() => openBook({ getItem: () => raw }), /đọc/);
  }
  assert.throws(() => openBook({ getItem() { throw Error(); } }), /đọc/);
});
