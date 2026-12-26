import test from 'node:test';
import assert from 'node:assert/strict';
import {connect, read, disconnect} from '../src/tree.mjs';
import {layout} from '../src/diagram.mjs';

test('AC-4, AC-5, AC-7, AC-8 · So tất cả 4.096 đồ thị bốn mã với phép đóng bắc cầu', () => {
  const ids = [1, 2, 3, 4];
  const people = ids.map(id => ({id, name: 'An'}));
  const pairs = ids.flatMap(a => ids.filter(b => a !== b).map(b => [a, b]));
  let valid = 0;
  for (let mask = 0; mask < 2 ** pairs.length; mask++) {
    const links = pairs.filter((_, i) => mask & (1 << i));
    const reachable = Array.from({length: 5}, () => Array(5).fill(false));
    for (const [a, b] of links) reachable[a][b] = true;
    for (const mid of ids) {
      for (const a of ids) {
        for (const b of ids) reachable[a][b] ||= reachable[a][mid] && reachable[mid][b];
      }
    }
    const getItem = () => JSON.stringify({version: 1, people, links});
    if (ids.some(id => reachable[id][id])) {
      assert.throws(() => read({getItem}));
      continue;
    }
    valid++;
    const tree = read({getItem});
    const {rows, singles} = layout(tree);
    const depths = new Map(rows.flatMap((row, i) => row.map(p => [p.id, i])));
    assert.equal(depths.size + singles.length, 4);
    for (const [a, b] of links) {
      assert(depths.get(a) < depths.get(b));
      assert.deepEqual(disconnect(tree, a, b).links, links.filter(([x, y]) => a !== x || b !== y));
    }
    for (const [a, b] of pairs) {
      if (links.some(([x, y]) => a === x && b === y) || reachable[b][a]) {
        assert.throws(() => connect(tree, a, b));
      } else {
        assert.equal(connect(tree, a, b).links.length, links.length + 1);
      }
    }
  }
  assert.equal(valid, 543);
});
