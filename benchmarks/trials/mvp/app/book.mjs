// All mutations return new snapshots. Person IDs are never reused or renumbered.
export class RuleError extends Error {}

export function emptyBook() {
  return { version: 1, people: [], pairs: [] }
}

function nextId(book) {
  return 'P' + String(book.people.length + 1).padStart(3, '0')
}

function person(id, name, note) {
  if (!name.trim()) throw new RuleError('Vui lòng nhập tên thành viên.')
  return { id, name: name.trim(), note: note.trim() }
}

export function addPerson(book, name, note = '') {
  const entry = person(nextId(book), name, note)
  return { ...book, people: [...book.people, entry] }
}

function requirePerson(book, id) {
  if (!book.people.some(p => p.id === id)) {
    throw new RuleError('Thành viên không tồn tại. Hãy chọn lại từ sổ.')
  }
}

export function editPerson(book, id, name, note) {
  requirePerson(book, id)
  const changed = person(id, name, note)
  return { ...book, people: book.people.map(p => p.id === id ? changed : p) }
}

// Breadth-first search from child to parent. A shared ancestor need only be visited once.
function pathUp(pairs, start, target) {
  const parents = new Map()
  for (const {parent, child} of pairs) {
    if (!parents.has(child)) parents.set(child, [])
    parents.get(child).push(parent)
  }
  const via = new Map([[start, null]])
  const queue = [start]
  for (let i = 0; i < queue.length; i++) {
    const current = queue[i]
    if (current === target) {
      const path = []
      for (let id = current; id !== null; id = via.get(id)) path.push(id)
      return path.reverse()
    }
    for (const parent of parents.get(current) ?? []) {
      if (via.has(parent)) continue
      via.set(parent, current)
      queue.push(parent)
    }
  }
  return null
}

export function trace(book, start, target) {
  requirePerson(book, start)
  requirePerson(book, target)
  if (start === target) throw new RuleError('Hãy chọn hai người khác nhau để tra cứu.')
  return pathUp(book.pairs, start, target)
}

export function addPair(book, parent, child) {
  requirePerson(book, parent)
  requirePerson(book, child)
  if (parent === child) throw new RuleError('Một người không thể là cha/mẹ của chính mình.')
  if (book.pairs.some(p => p.parent === parent && p.child === child)) {
    throw new RuleError('Quan hệ này đã có trong sổ.')
  }
  if (pathUp(book.pairs, parent, child)) {
    throw new RuleError('Quan hệ này tạo thành vòng. Người con đã là tổ tiên của người được chọn làm cha/mẹ.')
  }
  return { ...book, pairs: [...book.pairs, {parent, child}] }
}

export function removePair(book, parent, child) {
  const pairs = book.pairs.filter(p => p.parent !== parent || p.child !== child)
  if (pairs.length === book.pairs.length) throw new RuleError('Sổ không có quan hệ này.')
  return { ...book, pairs }
}

// Reuse the write rules to check this small, append-only list of IDs and its current edges.
export function parseBook(text) {
  const raw = JSON.parse(text)
  if (raw?.version !== 1 || !Array.isArray(raw.people) || !Array.isArray(raw.pairs)) {
    throw new Error('Sai định dạng sổ')
  }
  let book = emptyBook()
  for (const p of raw.people) {
    if (p.id !== nextId(book) || p.name !== p.name.trim() || p.note !== p.note.trim()) {
      throw new Error('Sai định dạng thành viên')
    }
    book = addPerson(book, p.name, p.note)
  }
  for (const pair of raw.pairs) book = addPair(book, pair.parent, pair.child)
  return book
}
