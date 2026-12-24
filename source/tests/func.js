// node func.js part: gen | live | touch
const {start,game,ok,main}=require('./common.js');const part=process.argv[2];
main(async()=>{const T=part==='touch',{b,c,p,log}=await start({touch:T,w:1180,h:820});await p.evaluate(()=>{S.all=true});
 if(part==='gen'){await game(p,'words',1);
  // opens levels without waiting: the generators are synchronous
  const go=(f,ids,step=1)=>p.evaluate(([f,ids,step])=>{const F=eval(f),out=[];for(const id of ids)for(let l=1;l<=100;l+=step){LV(id).cur=l;if(location.hash!=='#'+id)history.replaceState(null,'','#'+id);open(id,l);let r;try{r=F(id,l)}catch(e){r='EX '+e.message}if(r)out.push(id+l+': '+r)}return out},['('+f+')',ids,step]);
  let r=await go((id,l)=>{const n=$$('#sl .sl').length,m=$$('.pk button').length;if(n!==m)return`slots ${n} buttons ${m}`;let c=0;for(;c<20&&G.k!=null;c++){const b=$$('.pk button').find(b=>b.dataset.k===String(G.k)&&!b.off);if(!b)return'no button for '+G.k;b.click()}return c===n?0:`clicked ${c} of ${n}`},['order']);
  ok('order: the first round can be filled on all 100 levels',!r.length,r.slice(0,3));
  r=await go(()=>{const{g,ws}=G.t,N=g.length,M=g[0].length,ln=[];for(let y=0;y<N;y++)for(let x=0;x<M;x++)for(const[a,b]of[[1,0],[0,1],[1,1],[1,-1]]){let s='';for(let q=y,w=x;q>=0&&w>=0&&q<N&&w<M;q+=a,w+=b)s+=g[q][w];ln.push(s,[...s].reverse().join(''))}
   const t=ln.join('|'),R=t.match(RUDE);if(R&&!ws.some(w=>{const s=w.cs.map(q=>g[q[0]][q[1]]).join('');return s.includes(R[0])||[...s].reverse().join('').includes(R[0])}))return'rude '+R[0];for(const w of ws){const W=w.cs.map(q=>g[q[0]][q[1]]).join('');if(!SPELL.some(s=>s[0].toUpperCase()===W))return W+' is not a word'}return 0},['wsearch']);
  ok('wsearch: no rude words, all words present on 100 levels',!r.length,r.slice(0,3));
  r=await go(()=>{const o=$$('#stage .opt').map(b=>b.dataset.k);if(new Set(o).size!==o.length&&cur.id!=='feel')return'same options '+o;return o.includes(String(G.k))?0:'no answer '+G.k+' in '+o},['words','logic','count','math','compare','feel']);
  ok('words, logic, count, math, compare, feel: one right answer is always there',!r.length,r.slice(0,4));
  r=await go(()=>{const n=G.t.dif.length;return n>0&&G.t.dif.every(i=>JSON.stringify(G.t.A[i])!==JSON.stringify(G.t.B[i]))?0:'dif '+n},['diff']);ok('diff: every difference is real',!r.length,r.slice(0,3));
  r=await go(()=>{const n=$$('.mem button').length;return n<4||n%2?'cards '+n:0},['pairs']);ok('pairs: even number of cards',!r.length,r.slice(0,3));
  r=await go(()=>$$('#bn [data-k]').some(b=>b.dataset.k===G.k)?0:'no basket',['sort']);ok('sort: basket for the first thing on every level',!r.length,r.slice(0,3));
  r=await go(()=>G.k?0:'nothing to press',['shop','monster']);ok('shop, monster: something right to press',!r.length,r.slice(0,3));
  const rest=await p.evaluate(()=>GAMES.filter(g=>g.n&&!['puzzle','order','wsearch','words','logic','count','math','compare','feel','diff','pairs','sort','shop','monster'].includes(g.id)).map(g=>g.id));
  r=await go(()=>$('#stage').children.length?0:'empty',rest,3);ok('all other games open on every third level',!r.length,r.slice(0,5))}
 if(part==='live'){
  const q=await Promise.all(['race','fly','bricks','catch'].map(async id=>{const s=await c.newPage();await s.goto(require('/home/user/qa/tools/lib.js').BASE);await s.waitForTimeout(400);await game(s,id,1);await s.waitForTimeout(14000);const r=await s.evaluate(()=>({e:ending,w:$('#win').hidden,sl:$$('#mid .on').length}));await s.close();return id+JSON.stringify(r)}));
  ok('race, fly, bricks, catch do not play by themselves',q.every(s=>s.includes('"e":false')&&s.includes('"sl":0')),q.join(' '));
  await game(p,'monster',50);await p.evaluate(()=>{const b=$(`.fd [data-k="${G.k}"]`);b.click();b.click();b.click()});await p.waitForTimeout(2500);let r=await p.evaluate(()=>pipK);ok('monster: three fast taps are one step',r===1,r);
  await game(p,'shop',50);await p.evaluate(()=>{for(let i=0;i<30;i++){const k=G.k;if(k)$(`.cn [data-c="${k}"]`).click()}});await p.waitForTimeout(2600);r=await p.evaluate(()=>pipK);ok('shop: fast coins pay one thing once',r===1,r);
  await game(p,'piano',13);for(let i=0;i<60;i++){const e=await p.evaluate(i=>{if(ending)return 1;const b=$(`[data-i="${1+i%8}"]`),r=b.getBoundingClientRect(),o={bubbles:true,pointerId:1,isPrimary:true,clientX:r.left+20,clientY:r.top+50};b.dispatchEvent(new PointerEvent('pointerdown',o));b.dispatchEvent(new PointerEvent('pointerup',o));return 0},i);if(e){r=i;break}await p.waitForTimeout(70)}ok('piano 13 ends by itself',r>=15&&r<=45,r);
  await game(p,'salon',50);const f=await p.evaluate(()=>new Promise(res=>{const t=[];let l=performance.now(),n=0;const cv=$('#stage canvas'),s=cv.getBoundingClientRect(),g=G.t,ev=(k,a)=>cv.dispatchEvent(new PointerEvent(k,{bubbles:true,pointerId:1,buttons:1,clientX:s.left+g.cx+Math.cos(a)*g.r0*1.3,clientY:s.top+g.cy+Math.sin(a)*g.r0*1.3}));ev('pointerdown',0);const go=x=>{t.push(x-l);l=x;ev('pointermove',n/9);if(++n<120)requestAnimationFrame(go);else{t.sort((a,b)=>a-b);res([t[60].toFixed(1),t[114].toFixed(1)])}};requestAnimationFrame(go)}));ok('salon frame time while cutting, ms (half, 95%)',+f[0]<40,f.join(' '))}
 if(part==='touch'){const cd=await c.newCDPSession(p),te=(type,pts)=>cd.send('Input.dispatchTouchEvent',{type,touchPoints:pts});
  await p.evaluate(()=>{window.ck=0;window.pd=0;addEventListener('click',()=>ck++,true);addEventListener('pointerdown',()=>pd++,true)});
  for(const id of['words','count','peek','sudoku','twins','night','shop','monster','feel','order','logic','pairs']){await game(p,id,40);if(id==='night')await p.waitForTimeout(3500);await te('touchStart',[{x:8,y:812,id:1}]);await p.waitForTimeout(80);
   const q=await p.evaluate(()=>{ck=0;pd=0;const b=$('#stage .opt')||$('#stage button')||$('#stage canvas'),r=b.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]});
   await te('touchStart',[{x:8,y:812,id:1},{x:q[0],y:q[1],id:2}]);await p.waitForTimeout(60);await te('touchEnd',[{x:q[0],y:q[1],id:2}]);await p.waitForTimeout(150);const v=await p.evaluate(()=>[pd,ck]);await te('touchEnd',[]);await p.waitForTimeout(80);ok(id+': the other hand can press while one finger rests',v[0]>=1&&v[1]>=1,v.join())}
  // a second finger must not break a line that is being drawn
  await game(p,'wsearch',20);const m=await p.evaluate(()=>{const{ws,v}=G.t,w=ws[0],s=stage.getBoundingClientRect(),f=q=>[s.left+v.ox+(q[1]+.5)*v.u,s.top+v.oy+(q[0]+.5)*v.u];return[f(w.cs[0]),f(w.cs.at(-1))]});
  const A=m[0],B=m[1],M={x:(A[0]+B[0])/2,y:(A[1]+B[1])/2,id:1},O={x:1100,y:700,id:2},E={x:B[0],y:B[1],id:1};
  await te('touchStart',[{x:A[0],y:A[1],id:1}]);await te('touchMove',[M]);await te('touchStart',[M,O]);await te('touchMove',[E,O]);await te('touchEnd',[E]);await p.waitForTimeout(300);ok('wsearch: word is found with a second finger on the glass',await p.evaluate(()=>!!G.t.ws[0].ok));await te('touchEnd',[])}
 ok('no errors in the console',!log.length,log.slice(0,4).join(' | '));await b.close()});
