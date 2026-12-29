// Independent, post-design probes. Run against disposable copies only.
import assert from 'node:assert/strict';
import {read, change} from './app/registry.mjs';
import {get, open} from './app/tests/simulation.mjs';

function cards(people, links = []) {
  return read(JSON.stringify({version:1, people: people.map(([id,name,year='',note='']) =>
    ({id,name,year,note})), links}));
}

const book = cards([['D','An','1970','Đông'],['T','An','1970','Tây'],['M','Mai'],['S','Sơn'],
  ['B','Bình'],['U','Tú'],['V','Vân'],['N','Nam']], [['D','M'],['D','S'],['B','M'],['M','U'],['T','V'],['N','V']]);
const replace = {type:'replace', child:'M', parent:'D', next:'T'};
const after = change(book, replace);
assert.deepEqual(after.links.toSorted(), [['T','M'],['D','S'],['B','M'],['M','U'],['T','V'],['N','V']].sort());
assert.deepEqual(change(after, {...replace,parent:'T',next:'D'}), book);
console.log('Both sides occupied, unrelated links and round trip PASS');

const ambiguous = cards([['a','An','1970','Đông · 1980 · Tây'],
                         ['b','An · 1970 · Đông','1980','Tây'],['c','Mai']]);
await open(JSON.stringify(ambiguous));
get('list').children.find(x => x.dataset.id === 'c').onclick();
get('parents').children.at(-1).children.at(-1).onclick();
const options = get('select').children.filter(x => ['a','b'].includes(x.value));
assert.equal(options.length, 2);
assert.notEqual(options[0].value, options[1].value);
console.log('Two different IDs, option labels:', options.map(x => x.textContent));
console.log(options[0].textContent === options[1].textContent ? 'GAP identical labels' : 'PASS distinct labels');
