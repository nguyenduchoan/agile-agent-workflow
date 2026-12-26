import assert from 'node:assert/strict'
import { emptyBook, addPerson, addPair, removePair, parseBook, trace, RuleError } from '../../../app/book.mjs'

// The order is deliberately independent of the order in which the profiles were created.
// All five people have the exact same name AND note.
const ids=['P005','P002','P004','P001','P003']
const positions = ids.map((_,i)=>i)
const possible=positions.flatMap(p=>positions.filter(c=>c>p).map(c=>[p,c]))
let root=emptyBook()
for(const x of ids) root=addPerson(root, 'An', 'chi Nam')
function expected(edges){
  const matrix = ids.map(()=>ids.map(()=>false))
  for(const [p,c] of edges) matrix[c][p]=true
  for (const k of positions) for (const i of positions) for (const j of positions) {
    matrix[i][j] ||= matrix[i][k] && matrix[k][j]
  }
  return matrix
}
let traces=0, additions=0, removals=0
function compare(book, edges, reach){
  for (const i of positions) for (const j of positions) {
    traces++
    if (i===j){
      assert.throws(()=>trace(book, ids[i], ids[j]), RuleError)
      continue
    }
    const path=trace(book, ids[i], ids[j])
    if (!reach[i][j]) { assert.equal(path,null); continue }
    assert.equal(path[0],ids[i]); assert.equal(path.at(-1),ids[j])
    assert.equal(new Set(path).size,path.length)
    for (let t=1;t<path.length;t++){
      assert.ok(edges.some(([p,c])=>ids[p]===path[t] && ids[c]===path[t-1]))
    }
  }
}
for(let n=0;n<(1<<possible.length);n++){
  const edges=possible.filter((_,k)=>n&(1<<k)).reverse()
  const book=parseBook(JSON.stringify(edges.reduce((b,[p,c])=>addPair(b,ids[p],ids[c]),root)))
  const initial=JSON.stringify(book)
  const reach=expected(edges)
  compare(book,edges,reach)
  for (const p of positions) for (const c of positions) {
    additions++
    const create=()=>addPair(book, ids[p], ids[c])
    const known=edges.find(e=>e[0]===p && e[1]===c)
    if (p===c || known || reach[p][c]) {
      assert.throws(create, p===c ? /chính mình/ : known ? /đã có/ : /vòng/)
    } else {
      const changed=edges.concat([[p,c]])
      compare(create(),changed,expected(changed))
    }
    if(known) {
      removals++
      const rest=edges.filter(e=>e!==known)
      compare(removePair(book, ids[p], ids[c]),rest,expected(rest))
    }
  }
  assert.equal(JSON.stringify(book),initial)
}
console.log({graphs:1<<possible.length,traces,additions,removals})
