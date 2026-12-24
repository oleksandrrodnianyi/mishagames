// turns the screen in the middle of a game: nothing may be lost, cut off or broken
const {start,game,ok,main,SH}=require('./common.js');
main(async()=>{const {b,p,log}=await start({w:1180,h:820,touch:false});await p.evaluate(()=>{S.all=true});
 const st=()=>p.evaluate(()=>({n:cur.n,pip:typeof pipK==='number'?pipK:0,t:document.querySelectorAll('.on,.ok,.yes,.done').length,
  out:[...document.querySelectorAll('#stage button,#stage .drag,#stage .sl')].filter(e=>{if(e.closest('.strip,.dock,.pal'))return false;const r=e.getBoundingClientRect();return r.width&&getComputedStyle(e).visibility!=='hidden'&&(r.left<-6||r.right>innerWidth+6||r.top<-6||r.bottom>innerHeight+6)}).length,
  cv:[...document.querySelectorAll('#stage canvas')].filter(c=>Math.abs(c.getBoundingClientRect().width-stage.clientWidth)>3||Math.abs(c.getBoundingClientRect().height-stage.clientHeight)>3).length}));
 const [,,ids]=process.argv;const res=[];
 for(const q of ids.split(',')){const[id,l]=q.split(':');await p.setViewportSize({width:1180,height:820});await game(p,id,+l);await p.waitForTimeout(150);
  // one right move where the game tells what is right
  await p.evaluate(()=>{try{if(G.t&&typeof G.t.next==='function'){G.t.next();return}const k=G.k;const b=k!=null&&[...document.querySelectorAll('#stage [data-k]')].find(b=>b.dataset.k===String(k));if(b)b.click()}catch(e){}});await p.waitForTimeout(500);
  const a=await st();await p.setViewportSize({width:820,height:1180});await p.waitForTimeout(450);const c=await st();await p.setViewportSize({width:844,height:390});await p.waitForTimeout(450);const d=await st();await p.setViewportSize({width:390,height:844});await p.waitForTimeout(450);const e=await st();
  const bad=[];if(c.n!==a.n)bad.push('level changed');for(const[z,v]of[['820x1180',c],['844x390',d],['390x844',e]]){if(v.out)bad.push(z+' outside:'+v.out);if(v.cv)bad.push(z+' canvas not fitted');if(v.pip<a.pip)bad.push(z+' round lost')}
  if(e.t<a.t)bad.push(`marks ${a.t}->${c.t}->${d.t}->${e.t}`);if(bad.length)res.push(q+': '+bad.join('; '))}
 console.log(res.join('\n')||'rotation fine',log.join('\n'));await b.close()});
