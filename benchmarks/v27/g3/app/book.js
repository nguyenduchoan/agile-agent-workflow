"use strict";

// Tên dùng để tìm và nhận diện. Chỉ mã dùng để nối quan hệ.
function comparable(text) {
  return text.normalize("NFC").trim().replace(/\s+/gu, " ").toLocaleLowerCase("vi");
}

function findByName(book, text) {
  const query = comparable(text);
  return [...book.people.values()].filter(person => comparable(person.name).includes(query));
}

function invalid(line, reason) {
  throw new Error(`Dòng ${line} · ${reason}`);
}

function readBook(text) {
  const lines = text.normalize("NFC").split(/\r\n?|\n/);
  const header = lines[0].trim();
  const label = header.slice(1).trim();
  if (!header.startsWith("@") || !label || label.includes("|")) {
    invalid(1, "Thiếu hoặc sai nhãn bản. Viết @ rồi đến nhãn trên một dòng riêng.");
  }

  const people = new Map();
  const identities = new Map();
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const line = i + 1;
    const fields = lines[i].split("|").map(s => s.trim());
    if (fields.length > 4) invalid(line, "Thừa cột. Chỉ dùng | để ngăn các cột.");
    const [id, name, sign, list] = fields;
    if (!id) invalid(line, "Thiếu mã người.");
    if (id.includes(",")) invalid(line, "Mã người không được chứa dấu phẩy.");
    if (!name) invalid(line, "Thiếu tên.");
    if (!sign) invalid(line, "Thiếu dấu hiệu nhận biết.");
    if (people.has(id)) invalid(line, `Trùng mã người ${id} với dòng ${people.get(id).line}.`);

    const identity = JSON.stringify([comparable(name), comparable(sign)]);
    if (identities.has(identity)) {
      invalid(line, `Trùng tên và dấu hiệu với dòng ${identities.get(identity)}. Hãy đối chiếu nguồn.`);
    }
    identities.set(identity, line);
    const parents = list ? list.split(",").map(s => s.trim()) : [];
    people.set(id, {id, name, sign, parents: parents.sort(), children: [], line});
  }
  if (!people.size) invalid(2, "Cần ít nhất một người sau nhãn bản.");

  // Chỉ nối khi đã đọc hết các mã, kể cả các dòng sau dòng con.
  for (const {id, parents, line} of people.values()) {
    for (const [i, parent] of parents.entries()) {
      if (!parent) invalid(line, "Thiếu mã phụ huynh giữa các dấu phẩy hoặc ở đầu, cuối danh sách.");
      if (parent === id) invalid(line, `${id} không thể tự nối làm phụ huynh của mình.`);
      if (parent === parents[i - 1]) invalid(line, `Lặp mã phụ huynh ${parent}.`);
      if (!people.has(parent)) invalid(line, `Không tìm thấy mã phụ huynh ${parent} trong bản này.`);
      people.get(parent).children.push(id);
    }
  }
  for (const person of people.values()) person.children.sort();
  checkCycles(people);
  return {label, people};
}

function checkCycles(people) {
  const remaining = new Map();
  const ready = [];
  for (const person of people.values()) {
    remaining.set(person.id, person.parents.length);
    if (!person.parents.length) ready.push(person);
  }
  for (const person of ready) {
    for (const id of person.children) {
      const count = remaining.get(id) - 1;
      remaining.set(id, count);
      if (!count) ready.push(people.get(id));
    }
  }
  if (ready.length === people.size) return;

  // Trong phần dư có thể có cả hậu duệ vô can. Lần ngược tới mã bị lặp.
  const pending = id => remaining.get(id) > 0;
  let id = [...people.keys()].find(pending);
  const path = new Set();
  while (!path.has(id)) {
    path.add(id);
    id = people.get(id).parents.find(pending);
  }
  invalid(people.get(id).line, `Có vòng tổ tiên đi qua mã ${id}. Kiểm tra lại các mã phụ huynh.`);
}

if (typeof module !== "undefined") module.exports = {readBook, findByName};
