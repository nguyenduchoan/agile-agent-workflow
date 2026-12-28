import test from 'node:test'
import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {fileURLToPath} from 'node:url'
import {mkdtempSync,rmSync} from 'node:fs'
import {replaceParent,connect} from '../../../app/model.js'
const folder=fileURLToPath(new URL('.',import.meta.url))

test('QC | Thử mọi phép nối và thay trên các đồ thị không vòng có bốn người',()=>{
  const ids=[49,3,28,7]
  const people=ids.map((id,i)=>({id,name:'Quỳnh',note:'Xóm '+i}))
  const edges=ids.flatMap(p=>ids.filter(c=>p!==c).map(c=>[p,c]))
  // Phép kiểm riêng bằng bao đóng bắc cầu, không gọi lại hàm kiểm của ứng dụng.
  const key=(p,c)=>p+':'+c
  const pairs=links=>links.map(x=>key(...x)).sort()
  function valid(links){
    const path=new Set(pairs(links))
    if (path.size !== links.length) return false
    for(const k of ids) for(const i of ids) for(const j of ids)
      if(path.has(key(i,k))&&path.has(key(k,j))) path.add(key(i,j))
    return ids.every(i=>!path.has(key(i,i)))
  }
  let dags=0,checks=0,rejected=0
  for(let mask=0;mask<(1<<edges.length);mask++){
    const links=edges.filter((e,i)=>mask&(1<<i))
    if(!valid(links))continue
    dags++
    const input={version:1,people,links},before=structuredClone(input)
    const check=(tryIt,proposed,allowed=true)=>{
      if (allowed&&valid(proposed)){
        const result=tryIt()
        assert.deepEqual(result.people,before.people)
        assert.deepEqual(pairs(result.links),pairs(proposed))
      } else {assert.throws(tryIt);rejected++}
      assert.deepEqual(input,before)
      checks++
    }
    for(const p of ids)for(const c of ids)check(()=>connect(input,p,c),[...links,[p,c]])
    for(const [p,c] of links)for(const other of ids){
      const proposed=links.map(([a,b])=>[a===p&&b===c?other:a,b])
      check(()=>replaceParent(input,c,p,other),proposed,other!==p)
    }
  }
  assert.equal(dags,543)
  console.log('QC đồ thị', {dags,checks,rejected})
})

test('QC | AC-1 đến AC-7 qua DOM mô phỏng và Web Storage của Node giữa nhiều tiến trình',()=>{
  const temp=mkdtempSync(folder+'storage-')
  try {
    for(const order of ['Ben','Doi']){
      for(const stage of ['lap','nhan','sau','nguoc','vong','go','ghi','doi','sua','loi']){
        const child=spawnSync(process.execPath,['--experimental-webstorage','--disable-warning=ExperimentalWarning','--localstorage-file='+temp+'/'+order+'.sqlite',folder+'replay.mjs',order,stage],{encoding:'utf8',timeout:15000})
        if(child.stdout)process.stdout.write(child.stdout)
        assert.ifError(child.error)
        assert.equal(child.status,0,order+' '+stage+' '+child.stderr)
      }
    }
  } finally {rmSync(temp,{recursive:true,force:true})}
})
