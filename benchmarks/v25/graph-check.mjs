// External post-trial oracle. Enumerate directed graphs before calling production code.
// Only four vertices are needed to cover all label permutations of a diamond.
import assert from "node:assert/strict";
import { add, connect, decode, disconnect, emptyBook, relatives } from "./mvp/app/public/family.mjs";

const ids = ["01", "02", "03", "04"];
const pairs = ids.flatMap(a => ids.filter(b => a !== b).map(b => [a, b]));
const initial = ids.reduce((book, id) => add(book, "A", id), emptyBook());
const keys = items => items.map(item => item.id).sort();

function check(book, edges) {
  const loaded = decode(JSON.stringify(book));
  for (const id of ids) {
    const {parents, children} = relatives(loaded, id);
    assert.deepEqual(keys(children), edges.filter(([a]) => a === id).map(([, b]) => b).sort());
    assert.deepEqual(keys(parents), edges.filter(([, b]) => b === id).map(([a]) => a).sort());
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
