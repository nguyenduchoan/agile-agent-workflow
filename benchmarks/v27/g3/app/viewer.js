"use strict";

const byId = id => document.getElementById(id);
const source = byId("source");
const query = byId("query");
let book = null;

function resetSelection() {
  byId("family").hidden = true;
  byId("choose").hidden = false;
  for (const id of ["parents", "person", "children"]) byId(id).replaceChildren();
}

function draft() {
  book = null;
  byId("main").classList.remove("viewing");
  byId("guide").hidden = false;
  byId("catalog").hidden = byId("branch").hidden = true;
  byId("version").textContent = byId("count").textContent = "";
  byId("results").replaceChildren();
  query.value = "";
  query.disabled = true;
  resetSelection();
  byId("status").textContent = "Bản nháp chưa mở";
  byId("error").hidden = true;
  byId("error").textContent = "";
  source.removeAttribute("aria-invalid");
}

function showPerson(element, person) {
  const code = document.createElement("span");
  code.className = "code";
  code.textContent = person.id;
  const info = document.createElement("span");
  const name = document.createElement("strong");
  name.textContent = person.name;
  const sign = document.createElement("span");
  sign.className = "sign";
  sign.textContent = person.sign;
  info.append(name, sign);
  element.replaceChildren(code, info);
}

function personButton(person) {
  const button = document.createElement("button");
  button.type = "button";
  showPerson(button, person);
  button.addEventListener("click", () => {
    if (book?.people.get(person.id) === person) selectPerson(person);
  });
  return button;
}

function relatives(id, ids, relation) {
  const group = byId(id);
  group.replaceChildren(...ids.map(code => personButton(book.people.get(code))));
  if (!ids.length) group.textContent = `Chưa ghi nhận ${relation} trong bản này.`;
}

function selectPerson(person) {
  byId("choose").hidden = true;
  byId("family").hidden = false;
  showPerson(byId("person"), person);
  relatives("parents", person.parents, "phụ huynh");
  relatives("children", person.children, "con");
  for (const button of byId("results").children) {
    button.setAttribute("aria-current", String(button.firstChild.textContent === person.id));
  }
  byId("current").focus({preventScroll: true});
  byId("branch").scrollIntoView({block: "nearest"});
}

function search() {
  if (!book) return;
  resetSelection();
  const matches = findByName(book, query.value);
  byId("count").textContent = matches.length ? `${matches.length} người` : "Không có kết quả. Hãy thử tên khác.";
  byId("results").replaceChildren(...matches.map(personButton));
}

function focusSearch() {
  query.focus();
  query.select();
  byId("catalog").scrollIntoView({block: "nearest"});
}

byId("open").addEventListener("click", () => {
  draft();
  try {
    book = readBook(source.value);
  } catch (error) {
    byId("error").textContent = error.message;
    byId("error").hidden = false;
    source.setAttribute("aria-invalid", "true");
    source.focus();
    byId("error").scrollIntoView({block: "nearest"});
    return;
  }
  byId("status").textContent = "Đã mở";
  byId("version").textContent = book.label;
  byId("main").classList.add("viewing");
  byId("guide").hidden = true;
  byId("catalog").hidden = byId("branch").hidden = false;
  query.disabled = false;
  search();
  focusSearch();
});

byId("back").addEventListener("click", focusSearch);
byId("change").addEventListener("click", () => {
  source.focus();
  source.select();
});
query.addEventListener("input", search);
source.addEventListener("input", draft);

// Xóa cả trường biểu mẫu khi trình duyệt phục hồi trang cũ.
function clearPage() {
  source.value = "";
  draft();
}
window.addEventListener("pagehide", clearPage);
window.addEventListener("pageshow", clearPage);
