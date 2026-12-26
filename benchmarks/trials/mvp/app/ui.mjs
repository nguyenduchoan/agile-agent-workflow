import { addPerson, editPerson, addPair, removePair, trace, RuleError } from './book.mjs'
import { openBook, NeedsReload, SaveRefused } from './storage.mjs'

export function mount(doc, getStorage) {
  const el = id => doc.getElementById(id)
  const node = (tag, className, text = '') => {
    const e = doc.createElement(tag)
    e.className = className
    e.textContent = text
    return e
  }
  let session, editing, view = 'people'
  const editor = el('editor')
  const result = el('result')
  const person = id => session.book.people.find(p => p.id === id)
  const label = p => [p.name, p.note, p.id].filter(Boolean).join(' · ')

  function block(error) {
    if (editor.open) editor.close()
    el('workspace').hidden = el('stats').hidden = true
    el('notice').textContent = ''
    result.replaceChildren()
    el('blocked').hidden = false
    el('problem').textContent = error instanceof NeedsReload ? error.message :
      'Không mở được nơi lưu. Hãy kiểm tra quyền lưu dữ liệu của trình duyệt.'
    el('reload').focus()
  }

  el('reload').onclick = () => location.reload()
  el('guide-button').onclick = () => el('guide').showModal()
  el('understood').onclick = el('close-guide').onclick = () => el('guide').close()

  try {
    session = openBook(getStorage())
  } catch (error) {
    block(error)
    return
  }

  // The native picker handles keyboard and touch. Its visible caption can wrap long labels.
  function caption(id) {
    const selected = person(el(id).value)
    el(id + '-display').textContent = selected ? label(selected) : el(id).firstElementChild.textContent
  }
  function choices(id, prompt, selected = '') {
    const field = el(id)
    const placeholder = node('option', '', prompt)
    placeholder.value = ''
    field.replaceChildren(placeholder)
    for (const p of session.book.people) {
      const option = node('option', '', label(p))
      option.value = p.id
      field.append(option)
    }
    field.value = selected
    caption(id)
    field.onchange = () => {
      caption(id)
      if (id === 'from' || id === 'to') result.replaceChildren()
      else el('error').textContent = ''
    }
  }

  function identity(p) {
    const personLabel = node('div', 'identity')
    personLabel.append(node('strong', '', p.name))
    const detail = node('div', 'detail')
    if (p.note) detail.append(node('span', '', p.note))
    detail.append(node('span', 'code', p.id))
    personLabel.append(detail)
    return personLabel
  }

  function personRow(p) {
    const row = node('li', 'person-row')
    const initial = node('span', 'avatar', Array.from(p.name)[0].toLocaleUpperCase('vi'))
    initial.setAttribute('aria-hidden','true')
    const edit = node('button', 'edit')
    edit.innerHTML = '<svg class="icon" aria-hidden="true"><use href="#pencil"/></svg>Sửa'
    edit.setAttribute('aria-label', 'Sửa ' + label(p))
    edit.onclick = () => editDialog('edit', p)
    row.append(initial, identity(p), edit)
    return row
  }

  function pairRow(pair) {
    const row = node('li', 'pair-grid')
    const parent = person(pair.parent), child = person(pair.child)
    const remove = node('button', 'remove', 'Gỡ')
    remove.setAttribute('aria-label', 'Gỡ quan hệ ' + label(parent) + ' với ' + label(child))
    remove.onclick = () => editDialog('remove', pair)
    row.append(identity(parent), identity(child), remove)
    return row
  }

  function showList(nextView) {
    view = nextView
    const { people, pairs } = session.book
    const members = view === 'people'
    const entries = members ? people : pairs
    const canConnect = !members && people.length >= 2
    const addText = canConnect ? 'Thêm quan hệ' : 'Thêm người'
    el('people-view').setAttribute('aria-pressed', String(members))
    el('pairs-view').setAttribute('aria-pressed', String(!members))
    el('rows').setAttribute('aria-label', members ? 'Thành viên' : 'Quan hệ')
    el('pair-head').hidden = members || !pairs.length
    el('empty').hidden = entries.length > 0
    el('add').hidden = entries.length === 0
    el('start-label').textContent = el('add-label').textContent = addText
    el('start').onclick = el('add').onclick = () => editDialog(canConnect ? 'connect' : 'add')
    if (members) {
      el('empty-title').textContent = 'Sổ gia phả còn trống'
      el('empty-note').textContent = 'Thêm người đầu tiên để bắt đầu ghi gia phả.'
    } else {
      el('empty-title').textContent = 'Chưa có quan hệ'
      el('empty-note').textContent = canConnect
        ? 'Chọn hai người đã có trong sổ để ghi quan hệ cha mẹ ruột và con.'
        : 'Cần ít nhất hai thành viên để ghi quan hệ.'
    }
    el('rows').replaceChildren(...entries.map(members ? personRow : pairRow))
  }

  function refresh() {
    const { people, pairs } = session.book
    el('person-count').textContent = String(people.length)
    el('pair-count').textContent = String(pairs.length)
    showList(view)
    choices('from', 'Chọn người bắt đầu', el('from').value)
    choices('to', 'Chọn tổ tiên', el('to').value)
    const tooFew = people.length < 2
    el('from').disabled = el('to').disabled = el('find').disabled = tooFew
    result.replaceChildren()
    if (tooFew) result.append(node('p', 'hint', 'Cần ít nhất hai thành viên để tra cứu.'))
  }
  el('people-view').onclick = () => showList('people')
  el('pairs-view').onclick = () => showList('pairs')

  el('trace').onsubmit = event => {
    event.preventDefault()
    result.replaceChildren()
    let path
    try {
      path = trace(session.book, el('from').value, el('to').value)
    } catch (error) {
      if (!(error instanceof RuleError)) throw error
      result.append(node('p', 'error', error.message))
      return
    }
    if (!path) {
      result.append(node('p', 'absent', 'Chưa thấy đường đi lên theo dữ liệu đã ghi trong sổ này.'))
      return
    }
    const list = node('ol', 'path')
    for (const id of path) {
      const step = node('li', '')
      step.append(identity(person(id)))
      list.append(step)
    }
    result.append(node('h3', '', 'Một đường đi lên · ' + (path.length - 1) + ' bước'), list)
  }

  function editDialog(mode, entry) {
    editing = {mode, entry}
    const isProfile = mode === 'add' || mode === 'edit'
    const connecting = mode === 'connect'
    el('notice').textContent = el('error').textContent = ''
    el('profile').hidden = el('name').disabled = el('note').disabled = !isProfile
    el('connect').hidden = el('parent').disabled = el('child').disabled = !connecting
    el('disconnect').hidden = mode !== 'remove'
    el('save').className = mode === 'remove' ? 'primary danger' : 'primary'
    if (isProfile) {
      el('editor-title').textContent = entry ? 'Sửa thành viên' : 'Thêm người'
      el('profile-info').textContent = entry ? 'Giữ nguyên mã ' + entry.id + ' và các quan hệ đã ghi.'
        : 'Chỉ dùng tên giả. Mỗi người sẽ có một mã riêng, kể cả khi trùng tên.'
      el('name').value = entry?.name ?? ''
      el('note').value = entry?.note ?? ''
      el('save').textContent = entry ? 'Lưu thay đổi' : 'Lưu thành viên'
    } else if (connecting) {
      el('editor-title').textContent = 'Thêm quan hệ'
      choices('parent', 'Chọn cha/mẹ')
      choices('child', 'Chọn người con')
      el('save').textContent = 'Lưu quan hệ'
    } else {
      el('editor-title').textContent = 'Gỡ quan hệ này?'
      el('pair-confirm').textContent = label(person(entry.parent)) + ' là cha/mẹ của ' + label(person(entry.child)) + '.'
      el('save').textContent = 'Gỡ quan hệ'
    }
    editor.showModal()
    el(isProfile ? 'name' : connecting ? 'parent' : 'cancel').focus()
  }

  el('close').onclick = el('cancel').onclick = () => editor.close()
  el('change').onsubmit = event => {
    event.preventDefault()
    const {mode, entry} = editing
    const book = session.book
    let next, message
    try {
      if (mode === 'edit') {
        next = editPerson(book, entry.id, el('name').value, el('note').value)
        message = 'Đã cập nhật thành viên ' + entry.id + '.'
      } else if (mode === 'add') {
        next = addPerson(book, el('name').value, el('note').value)
        message = 'Đã thêm thành viên ' + next.people.at(-1).id + '.'
      } else if (mode === 'connect') {
        next = addPair(book, el('parent').value, el('child').value)
        message = 'Đã lưu quan hệ.'
      } else {
        next = removePair(book, entry.parent, entry.child)
        message = 'Đã gỡ quan hệ.'
      }
      session.save(next)
    } catch (error) {
      if (error instanceof NeedsReload) block(error)
      else if (error instanceof RuleError || error instanceof SaveRefused) {
        el('error').textContent = error.message
        if (error instanceof RuleError && !el('profile').hidden) el('name').focus()
      } else throw error
      return
    }
    editor.close()
    if (mode === 'add') view = 'people'
    refresh()
    el('notice').textContent = message
    el(el('add').hidden ? 'start' : 'add').focus({preventScroll:true})
  }

  refresh()
  el('workspace').hidden = el('stats').hidden = false
}
