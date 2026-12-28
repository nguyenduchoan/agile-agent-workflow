// Post-trial comparison. Same four labelled vertices and closure oracle as the earlier run.
import assert from "node:assert/strict";
import { openBook } from "./mvp/app/book.mjs";

const ids = ["01", "02", "03", "04"];
const pairs = ids.flatMap(a => ids.filter(b => a !== b).map(b => [a, b]));

function modify(raw, action, ...args) {
  const storage = { getItem: () => raw, setItem: (_, value) => { raw = value } };
  openBook(storage)[action](...args);
  return raw;
}

const connect = (raw, a, b) => modify(raw, "connect", a, b);
const disconnect = (raw, a, b) => modify(raw, "disconnect", a, b);
const initial = ids.reduce((raw, id) => modify(raw, "add", id, "An"), null);

function check(raw, edges) {
  const loaded = openBook({ getItem: () => raw });
  assert.deepEqual(loaded.people.map(p => p.code), ids);
  for (const id of ids) {
    assert.deepEqual(loaded.relatives(id, false).sort(), edges.filter(([a]) => a === id).map(([, b]) => b).sort());
    assert.deepEqual(loaded.relatives(id, true).sort(), edges.filter(([, b]) => b === id).map(([a]) => a).sort());
  }
}

let states = 0, proposals = 0, removals = 0;
for (let mask = 0; mask < 2 ** pairs.length; ++mask) {
  const edges = pairs.filter((_, index) => mask & (1 << index));
  const reachable = new Set(edges.map(([a, b]) => a + b));
  for (const k of ids) for (const i of ids) for (const j of ids) {
    if (reachable.has(i + k) && reachable.has(k + j)) reachable.add(i + j);
  }
  if (ids.some(i => reachable.has(i + i))) continue;
  ++states;
  const book = edges.reduce((value, [a, b]) => connect(value, a, b), initial);
  check(book, edges);
  for (const a of ids) for (const b of ids) {
    ++proposals;
    const row = edges.find(([p, c]) => p === a && c === b);
    if (row || a === b || reachable.has(b + a)) assert.throws(() => connect(book, a, b));
    else check(connect(book, a, b), [...edges, [a, b]]);
    if (row) {
      ++removals;
      check(disconnect(book, a, b), edges.filter(e => e !== row));
    }
  }
  check(book, edges);
}
assert.equal(states, 543);
console.log(JSON.stringify({states, proposals, removals}));
