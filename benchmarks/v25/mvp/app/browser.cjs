// Optional real-browser pass. Start the loopback server described in the overview first.
// Fresh isolated storage in each context. This never opens the user's default profile.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");

async function run(browser) {
  let context, page;
  async function reopen(fresh = false) {
    if (page) await page.close();
    if (fresh || !context) {
      if (context) await context.close();
      context = await browser.newContext();
    }
    page = await context.newPage();
    page.setDefaultTimeout(5000);
    await page.goto("http://127.0.0.1:8080/");
    await page.waitForSelector("#start:visible, #desk:visible");
  }
  const click = id => page.click("#" + id);
  const text = id => page.innerText("#" + id);
  const value = () => page.evaluate(() => localStorage.getItem("gia-pha.so-thu.v1"));
  async function submit(reason) {
    await click("submit");
    if (reason) {
      assert.match(await text("error"), reason);
      await click("cancel");
    } else {
      assert.equal(await page.isVisible("#popup"), false);
    }
  }
  async function create(name, hint = "", reason) {
    await click(await page.isVisible("#first") ? "first" : "create");
    await page.fill("#fullName", name);
    await page.fill("#sign", hint);
    await submit(reason);
  }
  async function edit(name, reason) {
    await click("edit");
    await page.fill("#fullName", name);
    await submit(reason);
  }
  async function connect(parent, child, reason) {
    await click("link");
    await page.selectOption("#parent", parent);
    await page.selectOption("#child", child);
    await submit(reason);
  }
  async function visit(code) {
    if (await page.isVisible("#lookup")) await page.selectOption("#lookup", code);
    else await page.locator("#people button").filter({ hasText: "Mã " + code }).click();
    assert.equal((await text("code")).toLowerCase(), "mã " + code);
  }
  async function compare(edges, size = 5) {
    assert.equal(await page.locator("#lookup option").count(), size);
    for (let i = 1; i <= size; i++) {
      const code = "0" + i;
      await visit(code);
      for (const [side, index] of [["parents", 1], ["children", 0]]) {
        const ids = edges.filter(pair => pair[index] === code).map(pair => pair[1-index]);
        const labels = await page.locator("#" + side + " small").allTextContents();
        assert.deepEqual(labels.map(t => t.slice(3, 5)).sort(), ids.sort());
        if (!ids.length) assert.equal(await text(side), "Chưa ghi nhận");
      }
    }
  }
  await reopen();
  assert.match(await page.innerText(".notice"), /dữ liệu giả.*một thẻ.*mất sổ/);
  await create("  ", "", /họ và tên/);
  assert.equal(await value(), null);
  await create(" Thu ");
  await reopen();
  await compare([], 1);
  assert.equal(await text("name"), "Thu");

  await create("An", "Đông");
  await create("An", "Tây");
  await click("link");
  for (const id of ["parent", "child"]) {
    const labels = await page.locator("#" + id + " option").allTextContents();
    assert.deepEqual(labels.slice(2), ["Mã 02 · An · Đông", "Mã 03 · An · Tây"]);
  }
  await click("cancel");
  await visit("02");
  await edit("  ", /họ và tên/);
  await edit("An Khê");
  await reopen();
  await visit("02");
  assert.equal(await text("name"), "An Khê");
  await edit("An");
  await visit("03");
  assert.equal(await text("hint"), "Tây");
  await create("Bình");
  await create("Chi");
  const original = [["01","02"],["02","04"],["02","05"]];
  for (const pair of original) await connect(...pair);
  await reopen();
  await compare(original);
  await visit("04");
  await page.click("#parents .member");
  assert.equal(await text("hint"), "Đông");
  await page.click("#parents .member");
  assert.equal(await text("name"), "Thu");
  await connect("02", "04", /đã có/);
  await visit("05");
  await edit("Mai");
  await compare(original);
  await edit("Chi");
  for (const [id, reason] of [["01", /chính mình/], ["04", /vòng/]]) {
    const before = await value();
    await connect(id, "01", reason);
    await reopen();
    assert.equal(await value(), before);
  }
  await visit("04");
  await page.click("#parents .remove");
  await submit();
  await reopen();
  const remaining = [["01","02"],["02","05"]];
  await compare(remaining);
  await connect("03","04");
  await reopen();
  await compare([...remaining,["03","04"]]);
  await connect("02","04");
  await connect("01","03");
  await reopen();
  await page.setViewportSize({width: 390, height: 844});
  await compare([...original,["03","04"],["01","03"]]);
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));

  await reopen(true);
  await create("An", "Đông");
  await create("Bình");
  await connect("01","02");
  const before = await value();
  await page.evaluate(() => {
    const write = Storage.prototype.setItem;
    Storage.prototype.setItem = function () {
      Storage.prototype.setItem = write;
      throw new DOMException("Thử lỗi ghi", "QuotaExceededError");
    };
  });
  await page.click("#children .remove");
  await submit(/Chưa lưu/);
  await compare([["01","02"]], 2);
  await reopen();
  assert.equal(await value(), before);
  await compare([["01","02"]], 2);
  await page.click("#parents .remove");
  await submit();
  await reopen();
  await compare([], 2);
  console.log("Chromium PASS · AC-1 đến AC-6");
}

(async () => {
  const browser = await chromium.launch();
  try { await run(browser); } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
