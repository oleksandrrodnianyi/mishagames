// Shared helper for the QA audit. It drives a real browser with real mouse / touch events. It never changes the game files.
const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');
const BASE=process.env.BASE||'http://localhost:8200/';
// opt: {w,h,touch,dpr,video:dir,reduced}
async function start(opt={}){const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});return{b,...await page(b,opt)}}
async function page(b,o={}){const c=await b.newContext({viewport:{width:o.w||1024,height:o.h||768},hasTouch:!!o.touch,isMobile:!!o.touch,deviceScaleFactor:o.dpr||1,serviceWorkers:o.sw?'allow':'block',...(o.reduced?{reducedMotion:'reduce'}:{}),...(o.video?{recordVideo:{dir:o.video,size:{width:o.w||1024,height:o.h||768}}}:{})});
  const p=await c.newPage(),log=[];p.on('pageerror',e=>log.push('PAGEERROR '+e.message+' '+(e.stack||'').split('\n')[1]));p.on('console',m=>['error','warning'].includes(m.type())&&log.push('CONSOLE '+m.type()+' '+m.text()));p.on('requestfailed',r=>log.push('REQFAILED '+r.url()));p.on('response',r=>r.status()>=400&&log.push('HTTP '+r.status()+' '+r.url()));
  await p.goto(BASE);await p.waitForTimeout(500);return{c,p,log}}
// opens a game on a level the way the app itself does (progress of that level is what the saved "cur" says)
async function game(p,id,level){await p.evaluate(([id,l])=>{const g=GAMES.find(g=>g.id===id);if(g.n&&l)LV(id).cur=l;if(location.hash==='#'+id)open(id,l);else location.hash=id},[id,level]);await p.waitForTimeout(900)}
// rectangle of an element inside the page
const rect=(p,sel,i=0)=>p.evaluate(([s,i])=>{const e=document.querySelectorAll(s)[i];if(!e)return null;const r=e.getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2,w:r.width,h:r.height,l:r.left,t:r.top}},[sel,i]);
async function dragTo(p,x0,y0,x1,y1,steps=8){await p.mouse.move(x0,y0);await p.mouse.down();await p.mouse.move(x1,y1,{steps});await p.mouse.up()}
// real multi-step touch drag through the DevTools protocol (use with touch:true)
async function touchDrag(p,x0,y0,x1,y1,steps=8){const s=await p.context().newCDPSession(p);const t=(type,x,y)=>s.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y,id:1}]});await t('touchStart',x0,y0);for(let i=1;i<=steps;i++)await t('touchMove',x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps);await t('touchEnd');await s.detach()}
const state=p=>p.evaluate(()=>({hash:location.hash,L,pipK,pipN,ending,stars:S.stars,done:cur?Object.keys(LV(cur.id).done).length:null,last:window.LAST,win:!document.querySelector('#win').hidden,title:document.querySelector('#mid').innerText}));
module.exports={start,page,game,rect,dragTo,touchDrag,state,BASE,fs};
