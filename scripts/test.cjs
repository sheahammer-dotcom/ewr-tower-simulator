// Dependency-free logic smoke tests. Browser/device rendering and real speech require live testing.
const vm=require('node:vm');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
class Element {
 constructor(id=''){this.id=id;this.value='';this.textContent='';this.innerHTML='';this.children=[];this.dataset={};this.style={};this.handlers={};this.classList={toggle(){}};}
 addEventListener(type,cb){this.handlers[type]=cb;}
 querySelector(){return this.words??=new Element();}
 appendChild(child){this.children.push(child);}
 getBoundingClientRect(){return {left:0,top:0,width:1000,height:650}}
}
const el=new Map();
const get=id=>{if(!el.has(id))el.set(id,new Element(id));return el.get(id)};
const context2d=new Proxy({createLinearGradient:()=>({addColorStop(){}})},{get:(o,k)=>o[k]??(()=>{})});
const canvas=get('scene'); canvas.getContext=()=>context2d;canvas.clientWidth=1000;canvas.clientHeight=650;
const tabs=['radar','runway','binoculars'].map(view=>Object.assign(new Element(),{dataset:{view}}));
const actions=['land','goAround','pushback','taxiRunway','lineup','takeoff'].map(action=>Object.assign(new Element(),{dataset:{action}}));
const document={getElementById:get,createElement:()=>new Element(),querySelectorAll:s=>s==='.tab'?tabs:actions,currentScript:{src:'https://example.com/ewr/assets/build/app.js'}};
let frame;
const ctx={document,window:{addEventListener(){}},Image:class{},URL,ResizeObserver:class{observe(){}},devicePixelRatio:1,performance:{now:()=>0},requestAnimationFrame:cb=>{frame=cb;return 1},setInterval(){},navigator:{}};
vm.runInNewContext(fs.readFileSync(path.join(root,'app.js'),'utf8'),ctx);
assert.match(get('selectedCard').innerHTML,/UNITED 2147/);
get('command').value='JetBlue 602, runway 22L, cleared to land';
get('send').onclick();
assert.match(get('selectedCard').innerHTML,/JETBLUE 602.*CLEARED TO LAND/);
assert.match(get('comms').children.at(-1).words.textContent,/Cleared to land runway 22L/);
actions[1].onclick();
assert.match(get('selectedCard').innerHTML,/GO-AROUND/);
tabs[1].onclick();frame(1000);assert.match(get('viewTitle').textContent,/RUNWAY VIEW/);
tabs[2].onclick();frame(1016);assert.match(get('viewTitle').textContent,/BINOCULARS/);
tabs[0].onclick();frame(1032);assert.match(get('viewTitle').textContent,/TOWER VIEW/);
console.log('PASS: typed clearance, readback, go-around, view switching and frame drawing with mocked Canvas.');
(async()=>{
 const elements={updateGame:new Element(),updateStatus:new Element(),buildLabel:new Element()};
 const current='1234567890abcdef';let next=current,confirmed=false,replaced=null;
 const loc={href:'https://example.com/ewr/',replace:url=>{replaced=url}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'update.js'),'utf8'),{document:{querySelector:()=>({content:current}),getElementById:id=>elements[id]},URL,location:loc,Date,fetch:async()=>({ok:true,json:async()=>({build:next})}),confirm:()=>confirmed});
 const click=elements.updateGame.handlers.click;
 await click();assert.match(elements.updateStatus.textContent,/latest version/);
 next='fedcba0987654321';await click();assert.match(elements.updateStatus.textContent,/Update available/);assert.equal(replaced,null);
 confirmed=true;await click();assert.equal(new URL(replaced).searchParams.get('build'),next);
 console.log('PASS: current version check, update cancellation, and reload to published build.');
})().catch(e=>{console.error(e);process.exitCode=1});


// Validate the isolated Professional edition in the same deployment gate.
require('./test-pro.cjs');

require('./test-lounge.cjs');
