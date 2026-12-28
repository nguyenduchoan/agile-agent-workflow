export const blank = () => ({version: 1, people: [], links: []})

function clean(value) {
  if (typeof value !== 'string') throw Error('Trường dữ liệu không hợp lệ.')
  return value.trim().normalize('NFC')
}

function identity(name, note) {
  return JSON.stringify([name, note].map(s => s.toLocaleLowerCase('vi')))
}

function makeCard(book, id, name, note) {
  name = clean(name)
  note = clean(note)
  if (!name) throw Error('Cần nhập tên để ghi người này.')
  const key = identity(name, note)
  if (book.people.some(p => p.id !== id && identity(p.name, p.note) === key)) {
    throw Error('Đã có người cùng tên và dấu nhận biết. Hãy so lại thẻ hoặc bổ sung dấu phân biệt.')
  }
  return { id, name, note }
}

export function addPerson(book, name, note = '') {
  const id = book.people.reduce((n, p) => Math.max(n, p.id), 0) + 1
  const card = makeCard(book, id, name, note)
  return {...book, people: [...book.people, card]}
}

export function person(book, id) {
  const card = book.people.find(p => p.id === id)
  if (!card) throw Error('Người này không tồn tại trong sổ.')
  return card
}

export function editPerson(book, id, name, note) {
  person(book, id)
  const card = makeCard(book, id, name, note)
  return {...book, people: book.people.map(p => p.id === id ? card : p)}
}

export function family(book, id) {
  person(book, id)
  const parents = [], children = []
  for (const [parent, child] of book.links) {
    if (parent === id) children.push(person(book, child))
    if (child === id) parents.push(person(book, parent))
  }
  return { parents, children }
}

function addEdge(graph, parent, child) {
  if (!graph.has(parent) || !graph.has(child)) throw Error('Một trong hai người không tồn tại trong sổ.')
  if (parent === child) throw Error('Không thể làm phụ huynh của chính mình.')
  if (graph.get(parent).has(child)) throw Error('Đã có liên kết này. Hãy chọn phụ huynh hoặc con khác.')

  const pending = [child]
  const seen = new Set()
  while (pending.length) {
    const id = pending.pop()
    if (id === parent) {
      throw Error('Liên kết sẽ tạo vòng. Từ người con đã có đường đi xuống tới phụ huynh dự kiến. Hãy đối chiếu lại thẻ.')
    }
    if (seen.has(id)) continue
    seen.add(id)
    for (const next of graph.get(id)) pending.push(next)
  }
  graph.get(parent).add(child)
}

function graphOf({ people, links }) {
  const graph = new Map(people.map(p => [p.id, new Set()]))
  for (const pair of links) {
    if (!Array.isArray(pair) || pair.length !== 2) throw Error('Cặp liên kết không hợp lệ.')
    addEdge(graph, ...pair)
  }
  return graph
}

export function connect(book, parent, child) {
  addEdge(graphOf(book), parent, child)
  return {...book, links: [...book.links, [parent, child]]}
}

function findPair(book, parent, child) {
  const i = book.links.findIndex(([p,c]) => p === parent && c === child)
  if (i < 0) throw Error('Liên kết này không tồn tại trong sổ.')
  return i
}

export function disconnect(book, parent, child) {
  const i = findPair(book, parent, child)
  return {...book, links: book.links.filter((_, j) => i !== j)}
}

export function replaceParent(book, child, previous, next) {
  if (previous === next) throw Error('Hãy chọn phụ huynh khác với người đang ghi.')
  // Bỏ cặp cũ trên bản sao. Một cặp mới đã tồn tại phải gây lỗi, không gộp.
  const i = findPair(book, previous, child)
  const links = [...book.links]
  links.splice(i, 1)
  addEdge(graphOf({...book, links}), next, child)
  links.splice(i, 0, [next, child])
  return {...book, links}
}

export function validate(book) {
  if (book?.version !== 1 || !Array.isArray(book.people) || !Array.isArray(book.links)) {
    throw Error('Phiên bản hoặc cấu trúc sổ không phù hợp.')
  }
  const ids = new Set()
  const names = new Set()
  for (const {id,name,note} of book.people) {
    if (!Number.isSafeInteger(id) || id < 1 || ids.has(id) ||
        !name || clean(name) !== name || clean(note) !== note || names.has(identity(name,note))) {
      throw Error('Thẻ người không hợp lệ hoặc bị trùng.')
    }
    ids.add(id)
    names.add(identity(name, note))
  }
  graphOf(book)
  return book
}
