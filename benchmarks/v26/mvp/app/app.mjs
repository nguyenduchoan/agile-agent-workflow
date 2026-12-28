import {openBook} from './book.mjs'

const byId = id => document.getElementById(id)
function element(tag, text, className) {
  const node = document.createElement(tag)
  node.textContent = text
  node.className = className
  return node
}
function button(label, style, action) {
  const node = element('button', label, style)
  node.type = 'button'
  node.onclick = action
  return node
}

export function mount() {
  let book
  try {
    book = openBook(window.localStorage)
  } catch {
    byId('fatal').hidden = false
    byId('workspace').hidden = true
    return
  }

  byId('workspace').hidden = false
  let active = book.people[0]?.code
  const label = code => book.people.find(person => person.code === code).name + ' (' + code + ')'
  const notices = ['addNotice','linkNotice','profileNotice']
  function clearNotices() {
    for (const id of notices) byId(id).textContent = ''
  }
  function change(id, action, success) {
    clearNotices()
    const message = byId(id)
    try {
      action()
    } catch (error) {
      message.className = 'notice error'
      message.textContent = error.message
      return
    }
    render()
    message.className = 'notice'
    message.textContent = success
  }
  function show(code) {
    clearNotices()
    active = code
    renderProfile()
    byId('current').focus()
  }
  function disconnect(p, c) {
    const pair = label(p) + ' → ' + label(c)
    if (window.confirm('Gỡ liên hệ ' + pair + '? Cả hai hồ sơ sẽ được giữ lại.')) {
      change('profileNotice', () => book.disconnect(p,c), 'Đã gỡ ' + pair + '.')
    }
  }
  function renderGroup(group, parents) {
    const codes = book.relatives(active, parents)
    group.replaceChildren()
    if (!codes.length) group.append(element('p','Chưa ghi nhận trên bản này','unknown'))
    for (const code of codes) {
      const row = element('div','','relative')
      const [p,c] = parents ? [code, active] : [active, code]
      const remove = button('Gỡ','unlink', () => disconnect(p,c))
      remove.setAttribute('aria-label','Gỡ liên hệ ' + label(p) + ' → ' + label(c))
      row.append(button(label(code),'visit',() => show(code)), remove)
      group.append(row)
    }
  }
  function renderProfile() {
    const list = byId('people')
    list.replaceChildren()
    for (const {code} of book.people) {
      const person = button(label(code),'person',() => show(code))
      person.setAttribute('aria-current',String(code === active))
      list.append(person)
    }
    byId('empty').hidden = Boolean(active)
    byId('profile').hidden = !active
    if (!active) {
      byId('current').textContent = ''
      byId('parents').replaceChildren()
      byId('children').replaceChildren()
      return
    }
    byId('current').textContent = label(active)
    renderGroup(byId('parents'),true)
    renderGroup(byId('children'),false)
  }
  function render() {
    byId('count').textContent = book.people.length
    byId('linkCount').textContent = book.links.length + ' liên hệ'
    for (const id of ['parent','child']) {
      const select = byId(id)
      select.replaceChildren(optionText(id === 'parent' ? 'Chọn cha/mẹ' : 'Chọn con',''))
      for (const {code} of book.people) select.append(optionText(label(code),code))
      select.value = ''
    }
    byId('chooser').disabled = book.people.length < 2
    byId('needTwo').hidden = book.people.length >= 2
    renderProfile()
  }
  function optionText(name, code) {
    const option = element('option',name,'')
    option.value = code
    return option
  }
  byId('add').onsubmit = event => {
    event.preventDefault()
    const code = byId('code'), name = byId('name')
    change('addNotice', () => {
      active = book.add(code.value, name.value)
      code.value = name.value = ''
      name.focus()
    }, 'Đã thêm ' + name.value.trim() + ' (' + code.value.trim() + ').')
  }
  byId('connect').onsubmit = event => {
    event.preventDefault()
    const p = byId('parent').value, c = byId('child').value
    change('linkNotice', () => {
      book.connect(p,c)
      active = c
    }, p && c ? 'Đã nối ' + label(p) + ' → ' + label(c) + '.' : '')
  }
  byId('remove').onclick = () => {
    const name = label(active)
    if (book.links.some(pair => pair.includes(active)) || window.confirm('Xóa hồ sơ ' + name + ' khỏi bản này?')) {
      change('profileNotice', () => {
        book.remove(active)
        active = book.people[0]?.code
      }, 'Đã xóa ' + name + '.')
    }
  }
  render()
}

if (typeof document !== 'undefined') mount()
