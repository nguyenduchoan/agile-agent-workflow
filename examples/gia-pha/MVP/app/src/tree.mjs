export const KEY = 'gia-pha.ban-thu';

function clean(name) {
  const value = name.trim();
  if (!value) throw new Error('Vui lòng nhập tên có ít nhất một ký tự khác khoảng trắng.');
  return value;
}

export function add(tree, name) {
  // Không xóa người. Mã đã cấp luôn giữ nguyên cả sau khi sửa tên.
  const id = tree.people.reduce((max, p) => Math.max(max, p.id), 0) + 1;
  if (!Number.isSafeInteger(id)) throw new Error('Không thể cấp thêm mã hồ sơ.');
  return {...tree, people: [...tree.people, {id, name: clean(name)}]};
}

function requirePerson(tree, id) {
  if (!tree.people.some(person => person.id === id)) throw new Error('Hãy chọn hồ sơ đã lưu.');
}

export function rename(tree, id, name) {
  requirePerson(tree, id);
  return {...tree, people: tree.people.map(p => p.id === id ? {id, name: clean(name)} : p)};
}

function reaches(links, from, target) {
  const pending = [from];
  const visited = new Set();
  while (pending.length) {
    const current = pending.pop();
    if (current === target) return true;
    if (visited.has(current)) continue;
    visited.add(current);
    for (const [parent, child] of links) {
      if (parent === current) pending.push(child);
    }
  }
  return false;
}

function pairIndex(tree, parent, child) {
  return tree.links.findIndex(([a, b]) => a === parent && b === child);
}

export function connect(tree, parent, child) {
  requirePerson(tree, parent);
  requirePerson(tree, child);
  if (parent === child) throw new Error('Cha/mẹ và con phải là hai người khác nhau.');
  if (pairIndex(tree, parent, child) !== -1) throw new Error('Quan hệ này đã có trên cây.');
  if (reaches(tree.links, child, parent)) {
    throw new Error('Quan hệ này tạo vòng tổ tiên. Hãy kiểm tra lại mã của hai người.');
  }
  return {...tree, links: [...tree.links, [parent, child]]};
}

export function disconnect(tree, parent, child) {
  const index = pairIndex(tree, parent, child);
  if (index === -1) throw new Error('Không tìm thấy quan hệ đã chọn.');
  return {...tree, links: tree.links.filter((_, i) => i !== index)};
}

// Kiểm tra cả dữ liệu đọc lại. Dùng cùng quy tắc với khi nhập từng cặp.
function validate(tree) {
  const invalid = new Error('Bản lưu không hợp lệ.');
  if (tree?.version !== 1 || !Array.isArray(tree.people) || !Array.isArray(tree.links)) {
    throw invalid;
  }
  const ids = new Set();
  for (const person of tree.people) {
    const {id, name} = person ?? {};
    if (!Number.isSafeInteger(id) || id <= 0 || ids.has(id) ||
        typeof name !== 'string' || !name || name !== name.trim()) throw invalid;
    ids.add(id);
  }
  let checked = {...tree, links: []};
  for (const link of tree.links) {
    if (!Array.isArray(link) || link.length !== 2) throw invalid;
    checked = connect(checked, ...link);
  }
  return tree;
}

export function read(store) {
  const raw = store.getItem(KEY);
  if (raw === null) return {version: 1, people: [], links: []};
  return validate(JSON.parse(raw));
}

export function write(store, next) {
  store.setItem(KEY, JSON.stringify(validate(next)));
}
