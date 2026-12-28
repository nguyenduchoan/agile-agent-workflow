'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {openPage}=require('../../../app/tests/dom');
const {readBook}=require('../../../app/book');

// Nguồn giả. Phiếu cạnh riêng bên dưới không dùng bộ đọc sổ để tính đáp án.
const a='A|Vinh|1960 Đồi|L', b='B|Vinh|1960 Bến|H';
const v1=['@v1','L|Lan|Vườn','H|Huệ|Hồ','D|Diệp|Làng',a,b,'N|Nam|Sân|A,D','M|Mai|Phố|A'].join('\n');
const v2=['@v2','M|Mai|Phố|A','N|Nam|Sân|B,D',b,a,'D|Diệp|Làng','H|Huệ|Hồ','L|Lan|Vườn'].join('\n');
const v3=v1.replace('@v1','@v3').replace('|A,D','|A,D,B');
const v4=v2.replace('@v2','@v4').replace('|B,D','|D').replace('B|Vinh','B|Bình');
const v5=v4.replace('@v4','@v5').replace('Sân|D','Sân|D,B');
const people={N:['Nam','Sân'],M:['Mai','Phố'],A:['Vinh','1960 Đồi'],B:['Vinh','1960 Bến'],D:['Diệp','Làng'],L:['Lan','Vườn'],H:['Huệ','Hồ']};
const renamed={...people,B:['Bình','1960 Bến']};
const base=['AL','BH','MA','ND']; // mỗi cặp là con trước, phụ huynh sau
const first=[...base,'NA'], change=[...base,'NB'], add=[...base,'NA','NB'];

function session(){
 const {get,input,window,html}=openPage();
 const text=id=>get(id).textContent;
 const links=group=>get(group).children.filter(n=>n.tagName==='BUTTON');
 const key=node=>node.firstChild.textContent;
 const ids=group=>links(group).map(key).sort();
 const blank=()=>{
   assert.equal(get('query').disabled,true);
   for(const k of ['catalog','branch','family'])assert.equal(get(k).hidden,true);
   for(const k of ['results','parents','children','version','person','count'])assert.equal(text(k),'');
   assert.equal(text('status'),'Bản nháp chưa mở');
 };
 function load(data){
   input('source',data); blank(); get('open').click();
   assert.equal(text('error'),'');
   assert.equal(get('query').disabled,false);
   assert.equal(text('version'),data.split('\n')[0].slice(1));
   assert.equal(get('branch').hidden,false);
   assert.equal(get('catalog').hidden,false);
 }
 function find(term,expected){
   input('query',term);
   assert.deepEqual(ids('results'),expected);
   assert.equal(get('family').hidden,true);
 }
 function checkNode(node,id,ref){
   const [code,info]=node.children;
   assert.deepEqual([code.textContent,...Array.from(info.children,child=>child.textContent)],[id,...ref[id]]);
 }
 function click(group,id,ref=people){
   const target=links(group).filter(n=>key(n)===id);
   assert.equal(target.length,1,group+'/'+id);
   checkNode(target[0],id,ref);
   target[0].click();
   assert.equal(get('family').hidden,false);
   checkNode(get('person'),id,ref);
   return key(get('person'));
 }
 function inspect(edges,ref=people){
   find('',Object.keys(ref).sort());
   const out={};
   for(const id of Object.keys(ref)){
     click('results',id,ref);
     out[id]={};
     for(const [group,col] of [['parents',0],['children',1]]){
       const adjacent=edges.filter(e=>e[col]===id).map(e=>e[1-col]).sort();
       assert.deepEqual(ids(group),adjacent,id+'/'+group);
       out[id][group]=ids(group);
       if(!adjacent.length) assert.equal(text(group),'Chưa ghi nhận '+(col?'con':'phụ huynh')+' trong bản này.');
       for(const x of adjacent){
         click(group,x,ref);
         click(col?'parents':'children',id,ref);
       }
     }
   }
   return out;
 }
 function walk(edges,via,up){
   const graph=inspect(edges);
   find('Nam',['N']); click('results','N');
   click('parents',via);
   const top=click('parents',up);
   click('children',via); click('children','N');
   find('Mai',['M']); click('results','M'); click('parents','A'); click('parents','L');
   return {ban:text('version'),phuHuynhN:graph.N.parents,conA:graph.A.children,conB:graph.B.children,quaVinh:top,phuHuynhM:graph.M.parents};
 }
 return {load,find,inspect,walk,click,ids,blank,text,window,get,input,html};
}

test('QC AC-1, AC-2, AC-3 · kiểm từng nút và đích, hướng ngược và bất biến',()=>{
 const s=session();
 s.blank();assert.equal(s.get('source').value,'');
 for(const x of ['Cách lập bản chép','Chỉ dùng dữ liệu giả','Trang không lưu dữ liệu','tự lưu bản chữ bên ngoài trang','chưa xác minh huyết thống']) assert.ok(s.html.includes(x));
 s.get('open').click(); s.blank(); assert.match(s.text('error'),/nhãn/);
 s.load('@t1\nS|Sen|Đồi');s.find('Sen',['S']);s.inspect([],{S:['Sen','Đồi']});
 s.load(v1);s.find('Vinh',['A','B']); s.click('results','A');s.click('results','B');
 s.find('Quế',[]); assert.match(s.text('count'),/Không có kết quả/);
 console.log('QC trước DOI',JSON.stringify(s.walk(first,'A','L')));
 s.load(v2); console.log('QC sau DOI',JSON.stringify(s.walk(change,'B','H')));
});

test('QC AC-4 và phản biện AC-3 · thêm rồi thay, cùng nhãn và cùng thứ tự dòng',()=>{
 const s=session();
 s.load(v1);s.load(v3); s.get('open').click();
 s.walk(add,'A','L'); s.walk(add,'B','H');
 const extra=v3.replace('@v3','@thu'), updated=extra.replace('A,D,B','B,D');
 s.load(extra);console.log('QC @thu bổ sung',JSON.stringify(s.walk(add,'B','H')));
 const old=s.get('results').firstChild;
 s.load(updated); old.click(); assert.equal(s.get('family').hidden,true);
 console.log('QC @thu thay',JSON.stringify(s.walk(change,'B','H')));
});

test('QC AC-5 · cấm tra cả Huệ ngoài vòng, giữ nguyên nháp, sửa được',()=>{
 const s=session();
 for(const [bad,why] of [
   [v1.replace('Vườn','Vườn|N'),/vòng tổ tiên/],
   [v1.slice(4),/nhãn/],[v1.replace('N|Nam','|Nam'),/Thiếu mã người/],
   [v1.replace('Nam',''),/Thiếu tên/],[v1.replace('Sân',''),/Thiếu dấu hiệu/],
   [v1.replace('M|Mai','N|Mai'),/Trùng mã/],[v1.replace('1960 Bến','1960 Đồi'),/Trùng tên và dấu hiệu/],
   [v1.replace('A,D','D,A,D'),/Lặp mã/],[v1.replace('A,D','A,d'),/mã phụ huynh d/],
   [v1.replace('A,D','N,A,D'),/tự nối/],
   [v1+'\nP|Phát|Đền|Q\nQ|Quy|Gò|P',/vòng tổ tiên/]
 ]){
   s.load(v1); s.find('Huệ',['H']); s.click('results','H');
   const old=s.get('results').firstChild;
   s.input('source',bad);s.blank();
   s.get('open').click(); old.click();s.blank();
   assert.equal(s.get('error').hidden,false); assert.match(s.text('error'),/^Dòng \d+/);
   assert.match(s.text('error'),why); assert.equal(s.get('source').value,bad);
   assert.throws(()=>s.input('query','Huệ'),/khóa/);
   if(bad.includes('Vườn|N'))console.log('QC vòng',s.text('error'),s.text('status'));
 }
 s.load(v2); s.walk(change,'B','H');
});

test('QC AC-6, AC-7 · ghi nguồn riêng, phiên mô phỏng, đảo rồi rút và phục hồi',()=>{
 const f=path.join(__dirname,'so-gia-'+process.pid+'.txt');
 fs.writeFileSync(f,v2,{flag:'wx'});
 try{
   const t=session();t.load(v2);t.input('source','@dở\nK|Kỳ');t.window.dispatchEvent(new Event('pagehide'));
   assert.equal(t.get('source').value,'');
   const s=session();s.blank();assert.equal(s.get('source').value,'');
   const saved=fs.readFileSync(f,'utf8'), swapped=saved.replace(b+'\n'+a,a+'\n'+b);
   assert.notEqual(saved,swapped);
   for(const input of [saved,swapped]){s.load(input);s.walk(change,'B','H')}
   for(const [book,edges] of [[v4,base],[v5,change]]){
     s.load(book);s.find('Vinh',['A']); s.find('Bình',['B']);s.inspect(edges,renamed);
   }
 }finally{fs.unlinkSync(f)}
});

test('QC bổ sung · bỏ cả người và nhánh, chuyển quan hệ sang mã chỉ khác hoa thường',()=>{
 const s=session();
 const ref={p:['Bách','Lạch'],P:['Bách','Vịnh'],C:['Cúc','Đá'],X:['Xuân','Sỏi']};
 s.load('@g\np|Bách|Lạch\nP|Bách|Vịnh\nC|Cúc|Đá|p\nX|Xuân|Sỏi|P');
 s.inspect(['Cp','XP'],ref);
 s.load('@g\np|Bách|Lạch\nP|Bách|Vịnh\nC|Cúc|Đá|P');
 s.find('Xuân',[]);const {X,...remaining}=ref;s.inspect(['CP'],remaining);
});

test('QC mô hình · toàn bộ 4096 đồ thị bốn mã, không có cạnh tự nối, đối chiếu bao đóng bắc cầu',()=>{
 const ids=['01','1','a','A'];
 let valid=0;
 for(let mask=0;mask<4096;mask++){
   let bit=0;
   const edge=ids.map((_,i)=>ids.map((_,j)=>i!==j && Boolean(mask&(1<<bit++))));
   const reach=edge.map(row=>row.slice());
   for(let k=0;k<4;k++)for(let i=0;i<4;i++)for(let j=0;j<4;j++)reach[i][j]||=reach[i][k]&&reach[k][j];
   const lines=ids.map((id,i)=>[id,'An','Bờ '+i,ids.filter((_,j)=>edge[i][j]).join(',')].join('|'));
   const input='@g\n'+lines.join('\n');
   if(reach.some((r,i)=>r[i]))assert.throws(()=>readBook(input),/vòng tổ tiên/);
   else{
     valid++;
     const graph=readBook(input).people;
     for(let i=0;i<4;i++){
       assert.deepEqual(graph.get(ids[i]).parents,ids.filter((_,j)=>edge[i][j]).sort());
       assert.deepEqual(graph.get(ids[i]).children,ids.filter((_,j)=>edge[j][i]).sort());
     }
   }
 }
 console.log('QC đồ thị',valid,'hợp lệ,',4096-valid,'có vòng');
 assert.equal(valid,543);
});
