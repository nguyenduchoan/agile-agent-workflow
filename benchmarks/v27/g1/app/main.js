import { addPerson, connect, disconnect, editPerson, family, person, replaceParent } from './model.js'
import { load, save } from './store.js'

const byId = id => document.getElementById(id)
function element(tag, text = '', className = '') {
  const el = document.createElement(tag)
  el.textContent = text
  el.className = className
  return el
}

function button(text, action, className = '') {
  const el = element('button', text, className)
  el.type = 'button'
  el.onclick = action
  return el
}

function label(card) {
  return 'Tên ' + JSON.stringify(card.name) + (card.note ? ' · Dấu ' + JSON.stringify(card.note) : '')
}

function badge(card) {
  const badge = element('span', '', 'badge')
  badge.append(element('strong', card.name))
  if (card.note) badge.append(element('small', 'Dấu · ' + card.note))
  return badge
}

export function start() {
  let book, storage, selected
  try {
    storage = window.localStorage
    book = load(storage)
  } catch {
    byId('locked').hidden = false
    byId('locked').textContent = 'Không đọc được sổ. Đã khóa ghi để giữ dữ liệu. Hãy kiểm tra quyền lưu trữ, phiên bản và nội dung sổ trước khi tải lại.'
    return
  }

  const editor = byId('editor')
  const fields = byId('fields')
  const message = byId('message')
  const create = byId('create')
  const change = byId('change')
  const changeError = byId('change-error')
  const createError = byId('create-error')

  function clearMessages() {
    message.textContent = createError.textContent = changeError.textContent = ''
  }

  function persist(build, errorArea, success, previous = '') {
    clearMessages()
    let candidate
    try {
      candidate = build()
    } catch (error) {
      errorArea.textContent = 'Chưa lưu. ' + error.message + previous
      return false
    }
    try {
      book = save(storage, candidate)
    } catch {
      errorArea.textContent = 'Chưa lưu. Hãy kiểm tra dung lượng và quyền ghi của trình duyệt rồi thử lại.' + previous
      return false
    }
    message.textContent = success
    return true
  }

  function visit(card) {
    clearMessages()
    selected = card.id
    render()
    byId('focus').focus({preventScroll:true})
    byId('branch').scrollIntoView({block:'nearest'})
  }

  function pick(card) {
    const el = button('', () => visit(card), 'pick')
    el.append(badge(card))
    el.setAttribute('aria-label', label(card))
    return el
  }

  function showRelations(direction, relatives) {
    const row = byId(direction)
    row.replaceChildren()
    if (!relatives.length) row.append(element('p', 'Chưa ghi liên kết.', 'unknown'))
    for (const card of relatives) {
      const parent = direction === 'parents' ? card : person(book, selected)
      const child = direction === 'parents' ? person(book, selected) : card
      const node = element('div', '', 'node')
      const actions = element('div', '', 'small-actions')
      if (direction === 'parents') actions.append(button('Thay', () => replace(parent, child)))
      actions.append(button('Gỡ', () => unlink(parent, child), 'danger'))
      node.append(pick(card), actions)
      row.append(node)
    }
  }

  function render() {
    const {people, links} = book
    byId('stats').textContent = people.length + ' người  ·  ' + links.length + ' liên kết'
    byId('empty').hidden = people.length > 0
    byId('branch').hidden = !people.length
    byId('need-more').hidden = people.length > 1
    byId('link').disabled = people.length < 2
    const registry = byId('registry')
    registry.replaceChildren()
    if (!people.length) {
      registry.append(element('p', 'Chưa ghi người nào.'))
      return
    }
    for (const card of people) {
      const el = pick(card)
      if (card.id === selected) el.setAttribute('aria-current', 'true')
      registry.append(el)
    }
    const current = person(book, selected)
    const {parents,children} = family(book, selected)
    showRelations('parents', parents)
    byId('focus').replaceChildren(badge(current), button('Sửa thẻ', () => rename(current)))
    showRelations('children', children)
  }

  function open(title, submit, build, success, previous, focusAfter) {
    clearMessages()
    fields.replaceChildren()
    byId('caption').textContent = title
    byId('commit').textContent = submit
    change.onsubmit = event => {
      event.preventDefault()
      if (!persist(build, changeError, success, previous)) return
      if (focusAfter) selected = focusAfter()
      editor.close()
      render()
    }
    change.oninput = () => { changeError.textContent = '' }
  }

  function field(title, control) {
    const wrapper = element('label', title)
    wrapper.append(control)
    fields.append(wrapper)
    return control
  }

  function select(title, initial = '') {
    const el = element('select')
    el.required = true
    const prompt = element('option', 'Chọn người…')
    prompt.value = ''
    el.append(prompt)
    for (const card of book.people) {
      const option = element('option', label(card))
      option.value = String(card.id)
      el.append(option)
    }
    el.value = String(initial)
    field(title, el)
    const preview = element('div', '', 'preview')
    el.onchange = () => {
      preview.replaceChildren()
      if (el.value) preview.append(badge(person(book, Number(el.value))))
    }
    el.onchange()
    fields.append(preview)
    return el
  }

  function fixed(title, card) {
    const row = element('div', '', 'fixed')
    row.append(element('span', title), badge(card))
    fields.append(row)
  }

  function rename(card) {
    open('Sửa thẻ', 'Lưu thay đổi',
      () => editPerson(book, card.id, name.value, note.value), 'Đã sửa thẻ và giữ nguyên liên kết.')
    fixed('Đang ghi', card)
    const name = field('Họ tên', element('input'))
    name.required = true
    name.value = card.name
    const note = field('Dấu nhận biết', element('input'))
    note.value = card.note
    fields.append(element('p', 'Chỉ sửa tên hoặc dấu của người này. Để đổi nhánh, hãy chọn “Thay” ở thẻ phụ huynh.'))
    editor.showModal()
  }

  function link() {
    open('Nối phụ huynh và con', 'Lưu liên kết',
      () => connect(book, Number(parent.value), Number(child.value)), 'Đã ghi liên kết.', '', () => Number(child.value))
    const parent = select('Phụ huynh', selected)
    const child = select('Con')
    editor.showModal()
  }

  function replace(parent, child) {
    open('Thay phụ huynh', 'Lưu thay đổi',
      () => replaceParent(book, child.id, parent.id, Number(next.value)), 'Đã thay phụ huynh.',
      ' Vẫn giữ liên kết đang ghi bên trên.')
    fixed('Con', child)
    fixed('Đang ghi', parent)
    const next = select('Đổi sang')
    fields.append(element('p', 'Chỉ thay một liên kết khi lưu. Các liên kết khác giữ nguyên.'))
    editor.showModal()
  }

  function unlink(parent, child) {
    open('Gỡ liên kết?', 'Gỡ liên kết',
      () => disconnect(book, parent.id, child.id), 'Đã gỡ liên kết. Cả hai thẻ vẫn còn trong sổ.')
    fixed('Phụ huynh', parent)
    fixed('Con', child)
    fields.append(element('p', 'Chỉ gỡ liên kết này. Cả hai thẻ vẫn còn và có thể nối lại.'))
    editor.showModal()
  }

  create.onsubmit = event => {
    event.preventDefault()
    if (!persist(() => addPerson(book, byId('new-name').value, byId('new-note').value),
      createError, 'Đã thêm người vào sổ.')) return
    selected = book.people.at(-1).id
    create.reset()
    render()
    byId('new-name').focus()
    byId('registry').scrollTop = byId('registry').scrollHeight
  }
  create.oninput = clearMessages
  byId('link').onclick = link
  byId('cancel').onclick = () => editor.close()
  editor.onclose = () => {
    if (editor.open) return
    fields.replaceChildren()
    change.onsubmit = null
    changeError.textContent = ''
  }
  selected = book.people[0]?.id
  create.reset()
  render()
  byId('workspace').hidden = false
}

if (typeof document !== 'undefined') start()
