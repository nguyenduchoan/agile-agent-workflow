export const key = 'gia-pha.ban-thu'

// Kiểm cả bản đọc lại lẫn bản dự kiến trước khi ghi.
function validate(book) {
  if (book?.version !== 1 || !Array.isArray(book.people) || !Array.isArray(book.links)) {
    throw Error('Bản lưu không đúng phiên bản hoặc cấu trúc.')
  }
  const descendants = new Map()
  const incoming = new Map()
  for (const {code, name} of book.people) {
    if (![code, name].every(v => typeof v === 'string' && v && v === v.trim())) {
      throw Error('Hãy nhập đủ họ tên và mã phiếu.')
    }
    if (descendants.has(code)) throw Error('Mã phiếu đã dùng. Hãy kiểm tra lại mã.')
    descendants.set(code, new Set())
    incoming.set(code, 0)
  }
  for (const pair of book.links) {
    if (!Array.isArray(pair) || pair.length !== 2) throw Error('Cặp mã không hợp lệ.')
    const [p, c] = pair
    if (!descendants.has(p) || !descendants.has(c)) throw Error('Hãy chọn cả cha/mẹ và con.')
    if (p === c) throw Error('Không thể nối một người với chính mình. Hãy chọn lại.')
    if (descendants.get(p).has(c)) throw Error('Liên hệ này đã được ghi. Hãy kiểm tra lại hai mã.')
    descendants.get(p).add(c)
    incoming.set(c, incoming.get(c) + 1)
  }

  // Bóc lần lượt các đỉnh không còn cạnh vào. Nếu còn đỉnh, đồ thị có vòng.
  const roots = [...incoming.keys()].filter(code => incoming.get(code) === 0)
  let count = 0
  while (roots.length) {
    count++
    for (const child of descendants.get(roots.pop())) {
      incoming.set(child, incoming.get(child) - 1)
      if (incoming.get(child) === 0) roots.push(child)
    }
  }
  if (count !== incoming.size) throw Error('Liên hệ này tạo vòng về tổ tiên. Hãy kiểm tra mã và chọn lại.')
}

export function openBook(storage) {
  let raw = storage.getItem(key)
  let book = raw === null ? {version:1, people:[], links:[]} : JSON.parse(raw)
  validate(book)

  function save(next) {
    validate(next)
    const encoded = JSON.stringify(next)
    try {
      if (storage.getItem(key) !== raw) throw Error()
      storage.setItem(key, encoded)
    } catch {
      throw Error('Chưa lưu. Hãy kiểm tra bộ nhớ trình duyệt, mở lại trang này và đối chiếu trước khi thử lại.')
    }
    raw = encoded
    book = next
  }

  return {
    get people() { return book.people },
    get links() { return book.links },
    add(code, name) {
      const person = {code:code.trim(), name:name.trim()}
      save({...book, people:[...book.people, person]})
      return person.code
    },
    remove(code) {
      if (book.links.some(pair => pair.includes(code))) {
        throw Error('Người này còn liên hệ. Chỉ có thể xóa hồ sơ đứng riêng.')
      }
      const people = book.people.filter(person => person.code !== code)
      if (people.length === book.people.length) throw Error('Không tìm thấy mã phiếu.')
      save({...book, people})
    },
    connect(p,c) {
      save({...book, links:[...book.links,[p,c]]})
    },
    disconnect(p,c) {
      const links = book.links.filter(([parent,child]) => parent !== p || child !== c)
      if (links.length === book.links.length) throw Error('Không tìm thấy liên hệ.')
      save({...book, links})
    },
    relatives(code, parents) {
      return book.links
        .filter(pair => pair[parents ? 1 : 0] === code)
        .map(pair => pair[parents ? 0 : 1])
    }
  }
}
