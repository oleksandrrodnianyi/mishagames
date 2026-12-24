// opens every level of every game and collects phrases that have no recording
const {start,game,ok,main}=require('./common.js');
main(async()=>{const {b,p,log}=await start({w:1180,h:820});await p.evaluate(()=>{S.all=true});await game(p,'words',1);await p.mouse.click(5,500);
 const n=await p.evaluate(async()=>{let n=0;for(const g of GAMES){for(let l=1;l<=(g.n?100:1);l++){if(g.n)LV(g.id).cur=l;history.replaceState(null,'','#'+g.id);open(g.id,l);if(G.again)G.again();n++;if(n%40===0)await nap(5)}}return n});
 await p.waitForTimeout(1500);const m=await p.evaluate(()=>[...(window.MISS||[])]);ok(n+' levels opened, every phrase has a recording',!m.length,m.join('|'));ok('no errors',!log.length,log.slice(0,3).join(' | '));await b.close()});
