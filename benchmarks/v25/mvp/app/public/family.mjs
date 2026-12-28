// The book is append-only for people. A person's code never depends on their name.
export const emptyBook = () => ({ version: 1, people: [], links: [] });

function validName(raw) {
  const name = raw.trim();
  if (!name) throw Error("Vui lòng nhập họ và tên, không chỉ dùng khoảng trắng.");
  return name;
}

export function person(book, id) {
  const found = book.people.find(p => p.id === id);
  if (!found) throw Error("Vui lòng chọn hồ sơ có trong sổ.");
  return found;
}

export function add(book, name, hint = "") {
  const id = String(book.people.length + 1).padStart(2, "0");
  const entry = { id, name: validName(name), hint: hint.trim() };
  return { ...book, people: [...book.people, entry] };
}

export function rename(book, id, name) {
  const updated = { ...person(book, id), name: validName(name) };
  return { ...book, people: book.people.map(p => p.id === id ? updated : p) };
}

export function relatives(book, id) {
  person(book, id);
  const parents = [], children = [];
  for (const pair of book.links) {
    if (pair.child === id) parents.push(person(book, pair.parent));
    if (pair.parent === id) children.push(person(book, pair.child));
  }
  return { parents, children };
}

// Two paths to a common ancestor are allowed. Only a path back to the
// prospective parent, starting at the child and going down, closes a cycle.
function reaches(book, start, target) {
  const stack = [start];
  const visited = new Set();
  while (stack.length) {
    const id = stack.pop();
    if (id === target) return true;
    if (visited.has(id)) continue;
    visited.add(id);
    for (const edge of book.links) {
      if (edge.parent === id) stack.push(edge.child);
    }
  }
  return false;
}

const samePair = (parent, child) => pair => pair.parent === parent && pair.child === child;

export function connect(book, parent, child) {
  person(book, parent);
  person(book, child);
  if (parent === child) throw Error("Một người không thể là cha/mẹ của chính mình.");
  if (book.links.some(samePair(parent, child))) throw Error("Quan hệ này đã có trong sổ.");
  if (reaches(book, child, parent)) {
    throw Error("Không thể nối vì sẽ tạo vòng. Người được chọn làm cha/mẹ đã là hậu duệ của người con.");
  }
  return { ...book, links: [...book.links, { parent, child }] };
}

export function disconnect(book, parent, child) {
  const index = book.links.findIndex(samePair(parent, child));
  if (index < 0) throw Error("Không tìm thấy liên kết này trong sổ.");
  return { ...book, links: book.links.filter((_, i) => i !== index) };
}

// Replay the same rules on load. Do not silently repair a partial or unknown format.
export function decode(raw) {
  const saved = JSON.parse(raw);
  if (saved.version !== 1 || !Array.isArray(saved.people) || !Array.isArray(saved.links)) {
    throw Error("Định dạng sổ không hợp lệ.");
  }
  let book = emptyBook();
  for (const p of saved.people) {
    book = add(book, p.name, p.hint);
    const entry = book.people.at(-1);
    if (entry.id !== p.id || entry.name !== p.name || entry.hint !== p.hint) {
      throw Error("Hồ sơ không hợp lệ.");
    }
  }
  for (const edge of saved.links) book = connect(book, edge.parent, edge.child);
  return book;
}
