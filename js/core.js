/* Shared engine: saving, sound, voice, levels, canvas and drag helpers. */
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const R=n=>Math.floor(Math.random()*n),pickOf=a=>a[R(a.length)],clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const mix=(a,r=Math.random)=>{a=[...a];for(let i=a.length;i>1;){const j=Math.floor(r()*i--);[a[i],a[j]]=[a[j],a[i]]}return a};
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
/* old tablets (Safari before 16) have no roundRect */
if(!CanvasRenderingContext2D.prototype.roundRect)CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h,r=0){r=Math.max(0,Math.min(+(Array.isArray(r)?r[0]:r)||0,Math.abs(w)/2,Math.abs(h)/2));this.moveTo(x+r,y);this.arcTo(x+w,y,x+w,y+h,r);this.arcTo(x+w,y+h,x,y+h,r);this.arcTo(x,y+h,x,y,r);this.arcTo(x,y,x+w,y,r);this.closePath()};
/* ---- saved on this device only ---- */
/* Several tabs may be open: before each write the stored copy is read again and joined with ours, so an old tab never wipes newer progress. S.gen grows on reset. */
const KEY='foxabc',FRESH=()=>({stars:0,snd:true,all:false,slow:false,hat:'',eyes:'',neck:'',lv:{},art:{},draw:'',gen:0,v:2}),isO=o=>!!o&&typeof o==='object'&&!Array.isArray(o),copy=o=>JSON.parse(JSON.stringify(o));
/* keep only values of the right type: one broken entry must not stop the games */
const tidy=o=>{const s=FRESH();if(!isO(o))return s;for(const k of['stars','gen'])if(Number.isFinite(o[k])&&o[k]>=0)s[k]=Math.floor(o[k]);for(const k of['snd','all','slow'])if(typeof o[k]==='boolean')s[k]=o[k];
  if(typeof o.draw==='string'&&/^data:image\//.test(o.draw))s.draw=o.draw;if(o.v===2)for(const k in WEARS)if(WEARS[k].includes(o[k]))s[k]=o[k];
  if(isO(o.lv))for(const id in o.lv){const q=o.lv[id];if(!isO(q))continue;const d={};if(isO(q.done))for(const n in q.done)if(/^\d+$/.test(n)&&n>=1&&n<=100)d[n]=1;s.lv[id]={cur:Number.isInteger(q.cur)&&q.cur>0&&q.cur<=100?q.cur:1,done:d}}
  if(o.v===2&&isO(o.art))for(const id in o.art)if(isO(o.art[id])){s.art[id]={};for(const k in o.art[id])if(/^#[0-9a-f]{3,8}$/i.test(o.art[id][k]))s.art[id][k]=o.art[id][k]}return s};
const stored=()=>{let o={};try{o=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}return tidy(o)};
let S=stored(),base=copy(S),dirty=false,badSave=false,saveT=0;
const join=o=>{if(o.gen>S.gen){for(const k of['stars','lv','art','draw','gen','hat','eyes','neck'])S[k]=o[k];return}
  if(o.gen===S.gen){S.stars=o.stars+Math.max(0,S.stars-base.stars);for(const id in o.lv){const a=S.lv[id],b=o.lv[id],c=base.lv[id];if(!a)S.lv[id]=b;else{Object.assign(a.done,b.done);if(c&&a.cur===c.cur)a.cur=b.cur}}
    for(const id in o.art){const a=S.art[id]=S.art[id]||{},b=o.art[id],c=base.art[id]||{};for(const k in b)if(a[k]===c[k])a[k]=b[k];for(const k in c)if(!(k in b)&&a[k]===c[k])delete a[k]}
    for(const k of['draw','hat','eyes','neck'])if(S[k]===base[k])S[k]=o[k]}
  for(const k of['snd','all','slow'])if(S[k]===base[k])S[k]=o[k]};
const flush=()=>{clearTimeout(saveT);saveT=0;if(!dirty)return;join(stored());try{localStorage.setItem(KEY,JSON.stringify(S));base=copy(S);dirty=false;badSave=false}catch(e){badSave=true}},save=()=>{dirty=true;if(!saveT)saveT=setTimeout(flush,250)};
addEventListener('pagehide',flush);addEventListener('storage',e=>{if(e.key!==KEY)return;const o=stored();join(o);base=copy(o);soundIcon();if(!cur)home()});
const LV=id=>S.lv[id]=S.lv[id]||{cur:1,done:{}};
/* ---- images ---- */
const src=n=>`a/${n}.webp`,emo=e=>`a/e/${EMO[e]}.webp`;
const P=e=>`<img class="pic" src="${emo(e)}" alt="" draggable="false">`,I=(n,c='')=>`<img class="${c}" src="${src(n)}" alt="" draggable="false">`;
const pics={};const im=u=>pics[u]||(pics[u]=Object.assign(new Image(),{src:u,decoding:'async'}));
const spr=(x,u,X,Y,w,h=w)=>{const i=im(u);if(i.complete&&i.naturalWidth)x.drawImage(i,X-w/2,Y-h/2,w,h)};
/* ---- sound ---- */
let AC,master;const wake=()=>{try{if(!AC){AC=new(window.AudioContext||window.webkitAudioContext)({latencyHint:'interactive'});master=AC.createGain();master.connect(AC.destination);if(navigator.audioSession)navigator.audioSession.type='playback'}if(AC.state!=='running')AC.resume()}catch(e){}};
/* a phrase that could not be heard (sound still locked by the browser, page hidden) is said again at the first chance */
let owed=false;const payBack=()=>{if(owed&&AC&&AC.state==='running'&&G&&!ending&&!paused()){owed=false;later(()=>!talking()&&G&&G.again&&G.again(),350)}};
for(const e of['pointerdown','pointerup','keydown'])addEventListener(e,()=>{wake();if(owed)setTimeout(payBack,120)},true);
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(G&&!ending)owed=true;flush();hush()}else{wake();setTimeout(payBack,300)}});
function tone(f,t=0,d=.15,type='sine',v=.16,to){if(!S.snd||!AC)return;const o=AC.createOscillator(),g=AC.createGain(),s=AC.currentTime+t;o.type=type;o.frequency.setValueAtTime(f,s);if(to)o.frequency.exponentialRampToValueAtTime(to,s+d);g.gain.setValueAtTime(v,s);g.gain.exponentialRampToValueAtTime(.001,s+d);o.connect(g).connect(master);o.start(s);o.stop(s+d)}
const fx={pop(){tone(420,0,.09,'triangle',.25,1300)},good(){wrong=0;goodAt=NOW();[660,990].forEach((f,i)=>tone(f,i*.07,.18,'triangle',.2))},no(){tone(240,0,.16,'sine',.16,180);slip()},jump(){tone(320,0,.18,'triangle',.15,780)},win(){[523,659,784,1047,1319].forEach((f,i)=>tone(f,i*.09,.3,'triangle',.2))},yum(){[300,360,300].forEach((f,i)=>tone(f,i*.12,.09,'square',.05))},tap(){tone(700,0,.05,'sine',.12)}};
/* One voice at a time: a tap may interrupt it, everything else waits for its turn. The first words wait until the game is on screen. */
const clips={},NOW=()=>performance.now(),nap=ms=>new Promise(r=>setTimeout(r,ms));let talk=[],talkId=0,talkEnd=0,pend=0,ready=Promise.resolve();
const talking=()=>pend===talkId&&pend>0||NOW()<talkEnd;
const clip=k=>clips[k]||(clips[k]=(()=>{const b=VOICE[k];if(!b){(window.MISS=window.MISS||new Set()).add(k);return Promise.resolve(null)}const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new Promise(r=>AC.decodeAudioData(u.buffer,r,()=>r(null)))})());
const hush=()=>{talkId++;talkEnd=0;talk.forEach(s=>{try{s.stop()}catch(e){}});talk=[]};
function say(...a){a=a.flat().map(k=>String(k).toLowerCase());window.LAST=a.join(' ');for(const k of a)if(!VOICE[k])(window.MISS=window.MISS||new Set()).add(k);if(!S.snd)return;if(document.hidden||!AC){owed=true;return}const ev=window.event;if(ev&&/^(pointer|click|key)/.test(ev.type))hush();const id=pend=++talkId;
  Promise.all([Promise.all(a.map(clip)),ready,nap(Math.max(0,talkEnd-NOW()+(talkEnd?260:0)))]).then(([bs])=>{if(id!==talkId)return;pend=0;if(AC.state!=='running'||document.hidden){owed=true;return}owed=false;talk=[];const t0=AC.currentTime+.03;let t=t0;const r=S.slow?.86:1;for(const b of bs)if(b){const s=AC.createBufferSource();s.buffer=b;s.playbackRate.value=r;s.connect(master);s.start(t);t+=b.duration/r+.11;talk.push(s)}talkEnd=NOW()+(t-t0)*1000;window.SAID&&SAID.push([a.join(' '),Math.round(NOW()),Math.round(talkEnd)])})}
/* ---- screen life cycle ---- */
let G=null,cur=null,offs=[],L=1,pipN=0,pipK=0,ending=false;const stage=$('#stage'),mid=$('#mid');
/* everything waits while a dialog is open or the page is hidden */
const paused=()=>!$('#dlg').hidden||document.hidden;
const later=(f,ms)=>{let t;const h={off:()=>clearTimeout(t)},go=()=>{if(paused())t=setTimeout(go,150);else f()};t=setTimeout(go,ms);offs.push(h.off);return h};
/* ---- help: a child who waits or makes mistakes hears the task again, then sees the answer ---- */
let wrong=0,goodAt=0,actAt=0,idleN=0,held=new Set(),touched=false,askT=null;
const act=()=>{actAt=NOW();idleN=0;touched=true};
const idle=()=>NOW()-actAt>(held.size?20000:10000);
const glow=b=>{if(!b)return;b.classList.remove('hnt');void b.offsetWidth;b.classList.add('hnt');setTimeout(()=>b.classList.remove('hnt'),2800)};
const showHint=()=>{if(!G||ending)return;if(G.hint)return G.hint();const k=G.k;if(k!==undefined&&k!==null)glow($$('[data-k]',stage).find(b=>b.dataset.k===String(k)&&b.getClientRects().length&&!b.off))};
const canHelp=()=>G&&(G.hint||'k'in G);
/* say the task again a little later; a new call or a right answer cancels the old one */
const reask=(ms=1300)=>{askT&&askT.off();const g=G,p=pipK;askT=later(()=>{if(G===g&&!ending&&pipK===p&&g.again)g.again()},ms)};
function slip(){wrong++;if(!canHelp()||ending)return;if(wrong===2)reask(1500);if(wrong>2)later(showHint,250)}
setInterval(()=>{if(!G||!G.again||paused()||talking()||ending){if(paused())actAt=NOW();return}const w=[9000,9000,15000][idleN];if(w&&NOW()-Math.max(actAt,talkEnd)>w){actAt=NOW();idleN++;askT&&askT.off();G.again();if(idleN>1)showHint()}},500);
/* letters and numbers to collect: gold on easy levels, after 5 seconds without success on medium ones, after a mistake on hard ones */
const gold=ok=>ok&&(gr(L)===0||(gr(L)===1?NOW()-goodAt>5000:wrong>0));
const on=(el,ev,f0,o)=>{const f=ev==='keydown'?e=>{if(!paused())f0(e)}:f0;el.addEventListener(ev,f,o);offs.push(()=>el.removeEventListener(ev,f,o))};
/* run f after at least min ms and once the voice has finished, but no later than max ms */
const afterTalk=(f,min,max)=>{const t=NOW(),go=()=>NOW()-t>=max||!talking()?f():later(go,70);return later(go,min)};
const clean=()=>{offs.forEach(f=>f());offs=[];G=null;hush();$('#win').hidden=true;$('#win').innerHTML='';stage.innerHTML='';stage.lock=0;mid.innerHTML='';ending=false;wrong=0;askT=null;$('#play').classList.remove('won')};
const svgArrow=r=>`<svg viewBox="0 0 40 40" style="transform:rotate(${r}deg)"><path d="M13 7 32 20 13 33z" fill="#ff7a1f" stroke="#ff7a1f" stroke-width="7" stroke-linejoin="round"/></svg>`;
const title=t=>mid.innerHTML=`<span>${t}</span>`;
function pips(n){pipN=n;pipK=0;drawPips()}
function drawPips(){let p=$('#pips');if(!p){p=document.createElement('div');p.id='pips';mid.append(p)}p.innerHTML=pipN>1?range(1,pipN).map(i=>I(i<=pipK?'star':'star0')).join(''):''}
/* rounds already done in the open level: leaving by accident does not lose them */
const part={};
/* one small success inside a level; the last one finishes the level */
function step(next,w){pipK++;askT&&askT.off();part[cur.id]={L,k:pipK};drawPips();fx.good();const y=document.createElement('img');y.src=src('star');y.className='yay';stage.append(y);setTimeout(()=>y.remove(),700);if(pipK>=pipN)later(()=>done(w),420);else afterTalk(next,620,3200)}
const nextLevel=(id,l,n)=>{const d=LV(id).done,f=[...range(l+1,n),...range(1,n)].find(i=>i<=n&&!d[i]&&isOpen(id,i));return f||(l<n?l+1:1)};
const PLAYI='<svg viewBox="0 0 40 40"><path d="M12 7 33 20 12 33z" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg>';
function done(w,line){
  if(ending)return;ending=true;const lv=LV(cur.id),n=cur.n||0,first=!lv.done[L];lv.done[L]=1;S.stars++;delete part[cur.id];G&&G.won&&G.won(first);const all=n&&range(1,n).every(i=>lv.done[i]),nx=n?nextLevel(cur.id,L,n):1;lv.cur=nx;save();fx.win();
  const b=$('#win');$('#play').classList.add('won');b.innerHTML=`<div class="bx">${I('star','st')}${all?`<div class="fx crw">${I('fox_happy','lay')+I('fox_w_crown','lay')}</div>`+`<b>All ${n} levels!</b>`:w?`${w[1]===null?'':P(w[1])}<b>${w[0]}</b>`:I('fox_wave','fx')+'<b>Great!</b>'}<div class="wb"><button class="btn" data-w="home" aria-label="Home">${$('#bk').innerHTML}</button><button class="btn" data-w="again" aria-label="Play this level again"><svg viewBox="0 0 40 40"><path d="M31 13A13 13 0 1 0 33 22" fill="none" stroke="#ff7a1f" stroke-width="6" stroke-linecap="round"/><path d="M34 4V17H21z" fill="#ff7a1f"/></svg></button><button class="opt go" data-w="next" aria-label="Next level">${PLAYI}</button></div></div>`+Array.from({length:26},(_,i)=>`<i style="left:${R(100)}%;background:${['#ff5d6c','#ffc933','#2f9bff','#3fcf5f','#9a5cff'][i%5]};animation-delay:${R(350)}ms"></i>`).join('');b.hidden=false;
  const p=all?PH.alld:line||pickOf(PRAISE),dup=w&&talking()&&window.LAST===w[0].toLowerCase(),praise=()=>w&&VOICE[w[0].toLowerCase()]?say(w[0],p):say(p);later(()=>dup?say(p):praise(),260);if(G)G.again=praise;
  let ok=false;later(()=>ok=true,450);later(()=>{if(!talking())say(PH.go)},9000);
  b.onclick=e=>{const q=e.target.closest('[data-w]');if(!q||!ok)return;ok=false;fx.tap();const d=q.dataset.w;if(d==='home')location.hash='home';else open(cur.id,d==='again'?L:nx)}}
/* a level is open if it is among the first three of its difficulty or follows what is already done */
const isOpen=(id,l)=>{const d=DIFF[gr(l)],dn=LV(id).done;let k=0;for(let i=d[1];i<=d[2];i++)if(dn[i])k++;return S.all||id==='color'||!!dn[l]||l-d[1]<k+3};
function open(id,l){const g=GAMES.find(g=>g.id===id);clean();cur=g;const lv=LV(id);L=l||lv.cur;if(g.n){L=clamp(L,1,g.n);if(!l&&!isOpen(id,L))L=nextLevel(id,0,g.n);else if(!l&&lv.done[L]&&!range(1,g.n).every(i=>lv.done[i]))L=nextLevel(id,L,g.n);lv.cur=L;save()}
  $('#lvb').hidden=!g.n;$('#lvb').setAttribute('aria-label','Level '+L);$('#lvb').innerHTML=g.n?`<i style="background:${DIFF[gr(L)][3]}"></i><span>Level </span>${L}`:'';$('#play').style.backgroundImage=`url(${src('bg_'+g.bg)})`;$('#play').style.backgroundPosition=g.pos||'center bottom';$('#play').dataset.g=id;pipN=1;pipK=0;actAt=goodAt=NOW();idleN=0;touched=false;owed=false;let on1;ready=new Promise(r=>on1=r);const h0=stage.clientHeight;G=PLAY[id](g.n?1+Math.round((L-1)/99*(g.n0-1)):1,L)||{};const q=part[id];if(q&&q.L===L&&pipN>q.k){pipK=q.k;drawPips()}if(G.size&&stage.clientHeight!==h0)G.size()/* the task line took a part of the screen */;szW=stage.clientWidth;szH=stage.clientHeight;Promise.race([Promise.all([nap(750),...$$('img',stage).map(i=>i.decode().catch(()=>0))]),nap(2500)]).then(on1)}
/* the tablet was turned: games with their own pixel layout draw the same position again */
let szW=0,szH=0,szT;new ResizeObserver(()=>{clearTimeout(szT);szT=setTimeout(()=>{const w=stage.clientWidth,h=stage.clientHeight;if(!w||!h||!G||w===szW&&h===szH)return;szW=w;szH=h;if(G.size&&!ending)G.size()},140)}).observe(stage);
const soundIcon=()=>$('#rp').classList.toggle('off',!S.snd);
function route(){$('#dlg').hidden=true;const g=GAMES.find(x=>x.id===location.hash.slice(1));$('#home').hidden=!!g;$('#play').hidden=!g;soundIcon();if(g)open(g.id);else{clean();cur=null;home()}}
/* canvas with a capped pixel count so big tablets stay smooth */
function canvas(draw){const c=document.createElement('canvas');c.className='g';const x=c.getContext('2d');stage.append(c);const v={c,x,W:0,H:0,q:1};
  const fit=()=>{const w=stage.clientWidth,h=stage.clientHeight;if(!w||!h)return;const d=Math.min(devicePixelRatio||1,2,Math.sqrt(2.4e6/(w*h)))*v.q;v.W=w;v.H=h;c.width=Math.round(w*d);c.height=Math.round(h*d);x.setTransform(d,0,0,d,0,0);v.fit&&v.fit()};
  const ro=new ResizeObserver(fit);ro.observe(stage);fit();let id,last=performance.now(),slow=0,nf=0;
  /* v.run: a game that moves by itself waits for the first touch and stops when nobody plays. Slow devices get fewer pixels. */
  const loop=t=>{id=requestAnimationFrame(loop);const gap=t-last;last=t;if(!v.W||paused())return;slow+=gap>26?1:0;if(++nf>=90){if(slow>60&&v.q>.55){v.q*=.8;fit()}slow=nf=0}const wait=v.run&&!ending&&(!touched||idle());draw(v,wait?0:clamp(gap/1000,0,.05),t/1000);if(wait){const r=clamp(Math.min(v.W,v.H)*.11,42,80)*(1+Math.sin(t/220)*.07),X=v.W/2,Y=v.H/2;disc(x,X,Y+5,r,'#0003');disc(x,X,Y,r,'#fff');x.fillStyle=x.strokeStyle='#35b53c';x.lineWidth=r*.2;x.lineJoin='round';x.beginPath();x.moveTo(X-r*.26,Y-r*.4);x.lineTo(X+r*.44,Y);x.lineTo(X-r*.26,Y+r*.4);x.closePath();x.fill();x.stroke()}};id=requestAnimationFrame(loop);offs.push(()=>{ro.disconnect();cancelAnimationFrame(id)});return v}
const pos=(v,e)=>{const r=v.c.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
const FT='Bals,"Comic Sans MS",sans-serif';
const txt=(x,t,X,Y,s,c)=>{x.font=`700 ${s}px ${FT}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle=c;x.fillText(t,X,Y+s*.05)};
const disc=(x,X,Y,r,c)=>{x.fillStyle=c;x.beginPath();x.arc(X,Y,r,0,7);x.fill()};
const coin=(x,X,Y,r,t,hot)=>{spr(x,src(hot?'coin':'coinw'),X,Y,r*2.1);txt(x,t,X,Y,r*(String(t).length>1?.95:1.2),'#432052')};
const litGold=()=>{goodAt=-1e9;wrong=Math.max(wrong,1)};
/* a golden ring around the right answer in canvas games */
const ring=(x,X,Y,r,t)=>{x.lineWidth=7;x.strokeStyle='#ffb91f';x.beginPath();x.arc(X,Y,r*(1.05+Math.sin(t*7)*.07),0,7);x.stroke();x.lineWidth=3;x.strokeStyle='#fff';x.stroke()};
/* every colour also has its own sign, so that the games work without telling red from green */
const SIGN={red:'M12 20C2 13 3 5 8 5c2 0 3 1 4 3 1-2 2-3 4-3 5 0 6 8-4 15z',orange:'M12 4a8 8 0 1 0 .01 0zM12 9a3 3 0 1 1-.01 0z',yellow:'M12 3l2.7 5.8 6.3.7-4.7 4.3 1.3 6.2L12 16.900 6.400 20l1.300-6.200L3 9.500l6.300-.700z',green:'M12 4 21 20H3z',blue:'M5 5H19V19H5z',purple:'M12 2 20 12 12 22 4 12z',pink:'M9 4h6v5h5v6h-5v5H9v-5H4V9h5z',brown:'M3 7H21V11H3zM3 14H21V18H3z'},ORBN={r:'red',o:'orange',y:'yellow',g:'green',b:'blue',v:'purple',p:'pink'};
const sign=(c,z='54%')=>SIGN[c]?`<svg viewBox="0 0 24 24" style="width:${z};height:${z};display:block"><path d="${SIGN[c]}" fill="#fff" stroke="#2a0f4a" stroke-opacity=".45" stroke-width="1.6" stroke-linejoin="round" paint-order="stroke" fill-rule="evenodd"/></svg>`:'';
const orbs={},orb=(x,k,X,Y,z)=>{let c=orbs[k];if(!c){const i=im(src('o_'+k));if(!i.complete||!i.naturalWidth)return;c=orbs[k]=document.createElement('canvas');c.width=c.height=176;const q=c.getContext('2d'),p=new Path2D(SIGN[ORBN[k]]);q.drawImage(i,0,0,176,176);q.translate(88,92);q.scale(3.5,3.5);q.translate(-12,-12);q.lineJoin='round';q.lineWidth=1.800;q.strokeStyle='#2a0f4a55';q.stroke(p);q.fillStyle='#ffffffd9';q.fill(p,'evenodd')}x.drawImage(c,X-z/2,Y-z/2,z,z)};
/* biggest square size for n things in a box */
const fitN=(n,W,H,max=260)=>Math.min(max,Math.max(...range(1,n).map(c=>Math.min(W/c,H/Math.ceil(n/c)))));
/* drag with instant follow; onDrop gets the centre point (counted from the finger, not from the picture, which may still be moving), returns true to keep the piece there */
function drag(el,o){el.classList.add('drag');let id=null,sx,sy,x0,y0,mv;const set=(x,y)=>{el._x=x;el._y=y;el.style.transform=`translate(${x}px,${y}px)`};el.set=set;
  on(el,'pointerdown',e=>{if(el.locked||id!==null||ending)return;e.preventDefault();id=e.pointerId;try{el.setPointerCapture(id)}catch(_){}sx=e.clientX;sy=e.clientY;x0=el._x;y0=el._y;mv=0;el.style.transition='';el.classList.add('up');o.start&&o.start(el)});
  on(el,'pointermove',e=>{if(e.pointerId!==id)return;mv=Math.max(mv,Math.hypot(e.clientX-sx,e.clientY-sy));set(x0+e.clientX-sx,y0+e.clientY-sy);o.move&&o.move(el)});
  const end=e=>{if(e.pointerId!==id)return;id=null;el.classList.remove('up');const X=el._x+el.offsetWidth/2,Y=el._y+el.offsetHeight/2;if(!(o.drop&&o.drop(el,X,Y,mv<8))){el.style.transition='transform .2s';set(o.stay?el._x:x0,o.stay?el._y:y0);setTimeout(()=>el.style.transition='',210)}};
  on(el,'pointerup',end);on(el,'pointercancel',end);return el}
const others=(l,n,pool=AZ)=>mix(pool.filter(a=>a!==l)).slice(0,n);
const slots=(w,got)=>{const n=got.indexOf(false);mid.innerHTML=P(w[1])+[...w[0]].map((c,i)=>`<span class="sl ${got[i]?'on':i===n?'nx':''}">${c.toUpperCase()}</span>`).join('')};
/* answer buttons: opts=[{h,k}], right key */
function ask(box,opts,right,ok,bad){box.onclick=e=>{const b=e.target.closest('.opt');if(!b||box.busy||b.classList.contains('no')||NOW()<(box.wait||0))return;const k=b.dataset.k;if(k===String(right)){box.busy=true;b.classList.add('yes');ok(b)}else{b.classList.add('no');box.wait=NOW()+700;fx.no();bad&&bad(k)}}}

/* ---- touches ---- */
/* Browsers make a click only for a single finger. With a resting palm or a second hand every tap must still count, so a click is made here when the browser did not make one. */
{const tp=new Map(),near=(e,p)=>Math.hypot(e.clientX-p.x,e.clientY-p.y)<17;let made=null;const own=e=>e.target.closest('input,label,textarea,a');
addEventListener('pointerdown',e=>{act();held.add(e.pointerId);if(e.pointerType!=='mouse')tp.set(e.pointerId,{x:e.clientX,y:e.clientY,t:NOW(),el:e.target})},true);
addEventListener('pointermove',e=>{if(e.buttons||e.pointerType==='mouse')act()},true);addEventListener('keydown',()=>{if(!paused())act()},true);
addEventListener('pointercancel',e=>{held.delete(e.pointerId);tp.delete(e.pointerId)},true);
addEventListener('pointerup',e=>{held.delete(e.pointerId);const p=tp.get(e.pointerId);tp.delete(e.pointerId);if(!p||own(e)||NOW()-p.t>1000||!near(e,p))return;const b=p.el.closest('button')||p.el;let seen=false;const see=ev=>{if(ev.isTrusted&&near(ev,p))seen=true};addEventListener('click',see,true);
  setTimeout(()=>{removeEventListener('click',see,true);if(seen||!p.el.isConnected||b.disabled)return;made={x:p.x,y:p.y,t:NOW()};p.el.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,clientX:e.clientX,clientY:e.clientY}))},e.isPrimary&&!tp.size?90:0)},true);
addEventListener('click',e=>{if(e.isTrusted&&e.detail&&made&&NOW()-made.t<450&&near(e,made)){e.stopImmediatePropagation();e.preventDefault()}},true)}
