// Independent reachability oracle. Enumerate every edge subset in a fixed order of five IDs.
// Test the product after creation and after removing each edge individually.
import assert from 'node:assert/strict'
import { emptyBook, addPerson, addPair, removePair, trace, parseBook } from './trials/mvp/app/book.mjs'

const base = Array.from({length: 5}, () => 'A').reduce((b, name) => addPerson(b, name), emptyBook())
const ids = base.people.map(p => p.id)
const candidates = ids.flatMap((parent, i) => ids.slice(i + 1).map(child => ({parent, child})))
let inspected = 0, queries = 0, removals = 0
function compare(book, expected) {
  const restored = parseBook(JSON.stringify(book))
  assert.deepEqual(restored.pairs, expected)
  assert.deepEqual(restored.people, base.people)
  const arcs = new Set(expected.map(({parent, child}) => child + '/' + parent))
  const reaches = new Set(arcs)
  for (const k of ids) for (const i of ids) for (const j of ids) {
    if (reaches.has(i + '/' + k) && reaches.has(k + '/' + j)) reaches.add(i + '/' + j)
  }
  for (const a of ids) for (const b of ids) {
    if (a === b) continue
    const answer = trace(restored, a, b)
    queries++
    if (!reaches.has(a + '/' + b)) {
      assert.equal(answer, null)
      continue
    }
    assert.equal(answer[0], a)
    assert.equal(answer.at(-1), b)
    assert.equal(new Set(answer).size, answer.length)
    for (let step = 1; step < answer.length; step++) {
      assert.ok(arcs.has(answer[step - 1] + '/' + answer[step]))
    }
    assert.throws(() => addPair(restored, a, b))
  }
  inspected++
}
for (let mask = 0; mask < 2 ** candidates.length; mask++) {
  const edges = candidates.filter((edge, i) => mask & (1 << i))
  const book = edges.reduce((b, {parent, child}) => addPair(b, parent, child), base)
  compare(book, edges)
  for (const edge of edges) {
    compare(removePair(book, edge.parent, edge.child), edges.filter(e => e !== edge))
    removals++
  }
}
console.log({ graphs: 2 ** candidates.length, removals, inspected, queries })

// Characterize the trial boundary. This observation is not an acceptance criterion.
let notes = ['Người con', 'An', 'An', 'An'].reduce((b, p) => addPerson(b, p), emptyBook())
for (const p of notes.people.slice(1)) notes = addPair(notes, p.id, notes.people[0].id)
const read = parseBook(JSON.stringify(notes))
console.log('Observed paths with ambiguous labels:', read.people.slice(1).map(p => trace(read, read.people[0].id, p.id)))
