// Chỉ giữ một chiều. Các đường tra đều được suy ra từ cùng tập cạnh.
export const empty = () => ({ version: 1, people: [], edges: [] });
export const person = (book, id) => book.people.find(p => p.id === id);
export const parents = (book, id) => book.edges.filter(([, c]) => c === id).map(([p]) => p);
export const children = (book, id) => book.edges.filter(([p]) => p === id).map(([, c]) => c);
export const clean = s => s.trim().normalize('NFC');
export const fold = s => clean(s).toLocaleLowerCase('vi');
export const KEY = 'so-gia-pha';

function requireThat(condition, message) {
  if (!condition) throw new Error(message);
}

function checkPerson(book, {id, name, hint}) {
  requireThat(Number.isSafeInteger(id) && id > 0, 'Mã người không hợp lệ.');
  requireThat(typeof name === 'string' && clean(name), 'Hãy nhập tên, không chỉ khoảng trắng.');
  requireThat(typeof hint === 'string' && clean(name) === name && clean(hint) === hint,
    'Hồ sơ sai định dạng.');
  const duplicate = book.people.some(p =>
    p.id !== id && fold(p.name) === fold(name) && fold(p.hint) === fold(hint));
  requireThat(!duplicate, 'Trùng tên và dấu hiệu. Hãy dùng người đã có hoặc bổ sung dấu hiệu khác.');
}

function reaches(edges, start, target) {
  const next = new Map();
  for (const [p, c] of edges) {
    if (!next.has(p)) next.set(p, []);
    next.get(p).push(c);
  }
  const seen = new Set([start]);
  const queue = [start];
  for (const from of queue) {
    for (const to of next.get(from) ?? []) {
      if (to === target) return true;
      if (!seen.has(to)) {
        seen.add(to);
        queue.push(to);
      }
    }
  }
  return false;
}

function checkEdge(book, parent, child) {
  requireThat(person(book, parent) && person(book, child), 'Hãy chọn hai hồ sơ đã ghi.');
  requireThat(parent !== child, 'Không thể nối một người với chính mình.');
  const current = parents(book, child);
  requireThat(!current.includes(parent), 'Đã ghi liên kết này. Không thể ghi trùng.');
  requireThat(current.length < 2, 'Đã có hai phụ huynh. Hãy chọn Thay nếu cần đính chính.');
  requireThat(!reaches(book.edges, child, parent),
    'Quan hệ tạo vòng. Người con sẽ là tổ tiên của chính mình. Hãy kiểm tra lại phiếu.');
}

// Tạo bản dự kiến, không sửa đối tượng đã ghi, kể cả khi bước kiểm cuối thất bại.
export function change(book, command) {
  const { type, parent, child, old } = command;
  if (type === 'add' || type === 'edit') {
    const id = type === 'edit' ? command.id : book.people.reduce((n,p) => Math.max(n,p.id),0) + 1;
    if (type === 'edit') requireThat(person(book,id), 'Không tìm thấy người cần sửa.');
    const value = { id, name: clean(command.name), hint: clean(command.hint ?? '') };
    checkPerson(book, value);
    const people = type === 'add' ? [...book.people, value]
      : book.people.map(p => p.id === id ? value : p);
    return { ...book, people };
  }

  requireThat(['link', 'replace', 'unlink'].includes(type), 'Không hiểu yêu cầu.');
  const edges = [...book.edges];
  if (type !== 'link') {
    const index = edges.findIndex(([p,c]) => p === old && c === child);
    requireThat(index >= 0, 'Liên kết cũ không còn. Hãy kiểm tra lại.');
    if (type === 'unlink') {
      edges.splice(index, 1);
      return { ...book, edges };
    }
    requireThat(old !== parent, 'Hãy chọn một phụ huynh khác người đang thay.');
    edges.splice(index, 1);
  }
  checkEdge({ ...book, edges }, parent, child);
  edges.push([parent, child]);
  return { ...book, edges };
}

export function validate(book) {
  const invalid = 'Bản lưu sai định dạng hoặc không hỗ trợ phiên bản này.';
  requireThat(book?.version === 1 && Array.isArray(book.people) && Array.isArray(book.edges), invalid);
  const checked = empty();
  for (const p of book.people) {
    requireThat(p && !person(checked, p.id), invalid);
    checkPerson(checked, p);
    checked.people.push(p);
  }
  for (const edge of book.edges) {
    requireThat(Array.isArray(edge) && edge.length === 2, invalid);
    checkEdge(checked, ...edge);
    checked.edges.push(edge);
  }
  return book;
}

// Gặp lỗi đọc thì chuyển sang chế độ khóa ghi cho tới khi mở lại trang.
export function load(storage) {
  const raw = storage.getItem(KEY);
  return raw === null ? empty() : validate(JSON.parse(raw));
}

export function save(storage, book, command) {
  const next = change(book, command);
  try {
    storage.setItem(KEY, JSON.stringify(next));
  } catch {
    throw new Error('Chưa lưu được. Sổ đã ghi vẫn giữ nguyên. Hãy kiểm tra quyền lưu và dung lượng rồi thử lại.');
  }
  return next;
}
