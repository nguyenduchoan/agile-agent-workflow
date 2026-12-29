export const clean = value => value.normalize('NFC').trim().replace(/\s+/gu, ' ');
export const relatives = (book, id, side) =>
  book.links.filter(pair => pair[1 - side] === id).map(pair => pair[side]);

function requireFact(condition, reason = 'Bản gia phả không đúng định dạng.') {
  if (!condition) throw new Error(reason);
}

function exactKeys(obj, ...keys) {
  return obj && typeof obj === 'object' && Object.keys(obj).length === keys.length &&
    keys.every(key => Object.hasOwn(obj, key));
}

// Mọi đường lưu và đọc dùng chung quy tắc, kể cả dữ liệu từ phiên trước.
function validate(book) {
  requireFact(exactKeys(book, 'version', 'people', 'links') && book.version === 1 &&
    Array.isArray(book.people) && Array.isArray(book.links));
  const labels = new Set();
  const children = new Map();
  for (const person of book.people) {
    requireFact(exactKeys(person, 'id', 'name', 'year', 'note'));
    const {id, name, year, note} = person;
    requireFact([id, name, year, note].every(v => typeof v === 'string' && v === clean(v)));
    requireFact(id && !children.has(id));
    requireFact(name, 'Hãy nhập tên gọi.');
    requireFact(!year || /^[1-9]\d{0,3}$/u.test(year), 'Nhập năm sinh bằng chữ số hoặc để trống.');
    const label = JSON.stringify([name, year, note]).toLocaleLowerCase('vi');
    requireFact(!labels.has(label), 'Đã có hồ sơ trùng thông tin. Hãy bổ sung dấu hiệu riêng để phân biệt.');
    labels.add(label);
    children.set(id, new Set());
  }
  for (const edge of book.links) {
    requireFact(Array.isArray(edge) && edge.length === 2);
    const [parent, child] = edge;
    requireFact(children.has(parent) && children.has(child), 'Thiếu hồ sơ ở một đầu liên kết.');
    requireFact(parent !== child, 'Không thể nối một người với chính mình.');
    requireFact(!children.get(parent).has(child), 'Đã có liên kết này. Các mối nối hiện tại được giữ nguyên.');
    children.get(parent).add(child);
  }

  const visiting = new Set(), done = new Set();
  function visit(id) {
    if (done.has(id)) return;
    requireFact(!visiting.has(id), 'Liên kết tạo vòng tổ tiên. Hãy kiểm tra lại các thế hệ.');
    visiting.add(id);
    for (const child of children.get(id)) visit(child);
    visiting.delete(id);
    done.add(id);
  }
  for (const id of children.keys()) visit(id);
  return book;
}

export function read(raw) {
  return raw === null ? {version: 1, people: [], links: []} : validate(JSON.parse(raw));
}

// Tạo bản dự kiến riêng. Không sửa book ngay cả khi một bước kiểm tra thất bại.
export function change(book, action) {
  const updated = structuredClone(book);
  const {people, links} = updated;
  const {type, parent, child, next} = action;
  if (type === 'add' || type === 'edit') {
    const fields = {name: clean(action.name), note: clean(action.note), year: clean(action.year)};
    if (type === 'add') {
      people.push({id: crypto.randomUUID(), ...fields});
    } else {
      const person = people.find(p => p.id === action.id);
      requireFact(person, 'Không tìm thấy hồ sơ cần sửa.');
      Object.assign(person, fields);
    }
  } else if (type === 'link') {
    links.push([parent, child]);
  } else {
    requireFact(type === 'remove' || type === 'replace');
    const index = links.findIndex(([p, c]) => p === parent && c === child);
    requireFact(index !== -1, 'Liên kết cần sửa không còn. Hãy xem lại cây.');
    if (type === 'remove') {
      links.splice(index, 1);
    } else {
      requireFact(next !== parent, 'Hãy chọn người thay khác với cha mẹ hiện tại.');
      links[index] = [next, child];
    }
  }
  return validate(updated);
}
