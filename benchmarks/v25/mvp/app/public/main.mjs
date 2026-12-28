import { add, rename, connect, disconnect, person, relatives } from "./family.mjs";
import { openBook } from "./storage.mjs";

const byId = id => document.getElementById(id);
const identity = p => ["Mã " + p.id, p.name, p.hint].filter(Boolean).join(" · ");
const normalize = value => value.toLocaleLowerCase("vi").normalize("NFD")
  .replace(/\p{M}/gu, "").replaceAll("đ", "d").trim();

function el(tag, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  return node;
}

function button(label, action, style) {
  const node = el("button", label, style);
  node.type = "button";
  node.onclick = action;
  return node;
}

function choices(select, people, selected, prompt = false) {
  select.replaceChildren();
  if (prompt) {
    const placeholder = el("option", "Chọn một người");
    placeholder.value = "";
    select.append(placeholder);
  }
  for (const p of people) {
    const row = el("option", identity(p));
    row.value = p.id;
    select.append(row);
  }
  select.value = selected;
}

function showError(message) {
  byId("error").textContent = message;
  byId("error").hidden = !message;
}

function formField(label, node, id) {
  const caption = el("label", label);
  caption.htmlFor = id;
  node.id = id;
  node.autocomplete = "off";
  node.oninput = () => showError("");
  byId("fields").append(caption, node);
  return node;
}

function modal(title, instructions, action, onSave, buildFields) {
  const popup = byId("popup");
  byId("title").textContent = title;
  byId("instructions").textContent = instructions;
  byId("submit").textContent = action;
  byId("fields").replaceChildren();
  byId("status").hidden = true;
  showError("");
  const focus = buildFields();
  byId("form").onsubmit = event => {
    event.preventDefault();
    onSave();
  };
  popup.showModal();
  focus.focus();
}

function mount(book) {
  let current = book.data.people[0]?.id;
  let noticeTimer;

  function select(id) {
    current = id;
    byId("filter").value = "";
    byId("status").hidden = true;
    render();
    byId("name").focus();
  }

  function save(args, nextId, message) {
    try {
      book.save(...args);
    } catch (error) {
      showError(error.message);
      return;
    }
    byId("popup").close();
    select(nextId ?? book.data.people.at(-1).id);
    clearTimeout(noticeTimer);
    const status = byId("status");
    status.textContent = message;
    status.hidden = false;
    noticeTimer = setTimeout(() => { status.hidden = true; }, 3200);
  }

  function addPerson() {
    const name = el("input"), hint = el("input");
    modal("Thêm người", "Chỉ dùng tên giả. Mỗi người được cấp một mã riêng.", "Lưu hồ sơ",
      () => save([add, name.value, hint.value], null, "Đã thêm người vào sổ."),
      () => {
        formField("Họ và tên", name, "fullName").required = true;
        formField("Dấu hiệu phân biệt (tùy chọn)", hint, "sign");
        hint.placeholder = "Ví dụ như tên nhánh hoặc quê quán";
        return name;
      });
  }

  function editName() {
    const p = person(book.data, current);
    const name = el("input");
    name.value = p.name;
    modal("Sửa tên", identity(p), "Lưu thay đổi",
      () => save([rename, p.id, name.value], p.id, "Đã lưu tên mới."),
      () => {
        formField("Họ và tên", name, "fullName").required = true;
        return name;
      });
    name.select();
  }

  function addLink() {
    const parent = el("select"), child = el("select");
    function choose(label, field, id, value) {
      formField(label, field, id);
      choices(field, book.data.people, value, true);
      const detail = el("small");
      field.onchange = () => {
        detail.textContent = field.value ? identity(person(book.data, field.value)) : "";
      };
      field.onchange();
      byId("fields").append(detail);
    }
    modal("Nối quan hệ", "Kiểm tra mã và dấu hiệu của cả hai người trước khi lưu.", "Lưu quan hệ",
      () => save([connect, parent.value, child.value], parent.value, "Đã nối cha/mẹ với con."),
      () => {
        choose("Cha/mẹ", parent, "parent", current);
        choose("Con", child, "child", "");
        return child;
      });
  }

  function removeLink(parent, child) {
    modal("Gỡ liên kết?", "Chỉ gỡ quan hệ dưới đây. Cả hai hồ sơ vẫn còn trong sổ.", "Gỡ liên kết",
      () => save([disconnect, parent.id, child.id], current, "Đã gỡ liên kết. Hai hồ sơ vẫn còn trong sổ."),
      () => {
        byId("fields").append(el("h4", "Cha/mẹ"), el("p", identity(parent)),
          el("h4", "Con"), el("p", identity(child)));
        return byId("cancel");
      });
  }

  function openPerson(p) {
    const node = button("", () => select(p.id), "member");
    node.append(el("strong", p.name), el("small", ["Mã " + p.id, p.hint].filter(Boolean).join(" · ")));
    return node;
  }

  function directory() {
    const query = normalize(byId("filter").value);
    const list = byId("people");
    list.replaceChildren();
    for (const p of book.data.people) {
      if (!normalize(identity(p)).includes(query)) continue;
      const row = openPerson(p);
      if (p.id === current) row.setAttribute("aria-current", "true");
      list.append(row);
    }
    if (!list.childElementCount) list.append(el("p", "Không tìm thấy người phù hợp."));
  }

  function group(id, people, active) {
    const container = byId(id);
    container.replaceChildren();
    if (!people.length) container.append(el("p", "Chưa ghi nhận", "missing"));
    for (const p of people) {
      const pair = id === "parents" ? [p, active] : [active, p];
      const row = el("div", "", "pair");
      const remove = button("Gỡ", () => removeLink(...pair), "plain remove");
      remove.setAttribute("aria-label", "Gỡ liên kết với " + identity(p));
      row.append(openPerson(p), remove);
      container.append(row);
    }
  }

  function render() {
    const { people, links } = book.data;
    byId("start").hidden = people.length > 0;
    byId("desk").hidden = !people.length;
    if (!people.length) return;
    const p = person(book.data, current);
    byId("counts").textContent = people.length + " hồ sơ · " + links.length + " liên kết";
    byId("initial").textContent = Array.from(p.name.split(/\s+/).at(-1))[0].toLocaleUpperCase("vi");
    byId("code").textContent = "Mã " + p.id;
    byId("name").textContent = p.name;
    byId("hint").textContent = p.hint;
    choices(byId("lookup"), people, p.id);
    directory();
    const { parents, children } = relatives(book.data, current);
    group("parents", parents, p);
    group("children", children, p);
  }

  byId("first").onclick = byId("create").onclick = addPerson;
  byId("edit").onclick = editName;
  byId("link").onclick = addLink;
  byId("cancel").onclick = () => byId("popup").close();
  byId("filter").oninput = directory;
  byId("lookup").onchange = () => select(byId("lookup").value);
  render();
}

byId("guide").onclick = () => byId("help").showModal();
byId("understood").onclick = () => byId("help").close();
byId("retry").onclick = () => location.reload();

let book;
try {
  book = openBook();
} catch (error) {
  byId("fatalMessage").textContent = error.message;
  byId("fatal").hidden = false;
}
if (book) mount(book);
