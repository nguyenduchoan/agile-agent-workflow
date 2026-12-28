// Run the delivered adapter against Node's real on-disk Web Storage across fresh processes.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { add, connect, disconnect, rename, relatives } from "./mvp/app/public/family.mjs";
import { KEY, openBook } from "./mvp/app/public/storage.mjs";

const phases = ["create", "remove", "reject", "replace", "rename", "damage", "recover"];
if (!process.argv[2]) {
  const dir = mkdtempSync(join(tmpdir(), "trial-restart-"));
  try {
    for (const phase of phases) {
      execFileSync(process.execPath, ["--experimental-webstorage", "--localstorage-file=" + join(dir, "test.db"),
        fileURLToPath(import.meta.url), phase], {stdio: "inherit"});
    }
    console.log("PASS", phases.length, "independent Node processes");
  } finally {
    rmSync(dir, {recursive: true, force: true});
  }
} else {
  const phase = process.argv[2];
  assert.ok(phases.includes(phase));
  if (phase === "recover") {
    assert.throws(() => openBook(localStorage));
    assert.equal(localStorage.getItem(KEY), "{");
  } else {
    const book = openBook(localStorage);
    function check(expected) {
      assert.equal(book.data.people.length, 5);
      for (const p of book.data.people) {
        const {parents, children} = relatives(book.data, p.id);
        const incoming = expected.filter(([a, b]) => b === p.id).map(([a]) => a);
        const outgoing = expected.filter(([a]) => a === p.id).map(([, b]) => b);
        assert.deepEqual(parents.map(r => r.id).sort(), incoming.sort());
        assert.deepEqual(children.map(r => r.id).sort(), outgoing.sort());
      }
    }
    const kept = [["01", "02"], ["02", "05"]];
    const updated = [...kept, ["03", "04"]];
    if (phase === "create") {
      assert.equal(book.data.people.length, 0);
      for (const name of ["T", "A", "A", "B", "C"]) book.save(add, name);
      for (const link of [...kept, ["02", "04"]]) book.save(connect, ...link);
    } else if (phase === "remove") {
      check([...kept, ["02", "04"]]);
      book.save(disconnect, "02", "04");
    } else if (phase === "reject") {
      check(kept);
      const protectedStore = openBook({
        getItem: key => localStorage.getItem(key),
        setItem() { throw new Error("test write unavailable"); },
      });
      assert.throws(() => protectedStore.save(connect, "03", "04"), /Chưa lưu/);
      assert.deepEqual(protectedStore.data, book.data);
    } else if (phase === "replace") {
      check(kept);
      book.save(connect, "03", "04");
    } else if (phase === "rename") {
      check(updated);
      book.save(rename, "02", "A2");
    } else if (phase === "damage") {
      check(updated);
      assert.deepEqual(book.data.people.map(p => p.name), ["T", "A2", "A", "B", "C"]);
      localStorage.setItem(KEY, "{");
    }
  }
}
