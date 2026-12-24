// the installable build: works offline, takes a new version when the child comes back to the menu
const fs=require('fs'),{start,game,ok,main}=require('./common.js');
main(async()=>{const D=process.env.DIR,{b,c,p}=await start({w:1180,h:820,sw:true});await p.evaluate(()=>navigator.serviceWorker.ready);await p.waitForTimeout(4000);await c.setOffline(true);await p.reload();await p.waitForTimeout(800);await p.evaluate(()=>{S.all=true;save()});
 for(const[id,l]of[['words',50],['puzzle',99],['pet',1],['feel',50],['bricks',50]]){await game(p,id,l);ok('offline '+id,await p.evaluate(()=>$$('#stage img').every(i=>i.complete&&i.naturalWidth>0)&&!!$('#stage').children.length))}
 await p.evaluate(()=>{location.hash=''});await c.setOffline(false);
 const f=D+'/sw.js',s=fs.readFileSync(f,'utf8');fs.writeFileSync(f,s.replace(/fox-[\w-]+/g,'fox-newer'));const h=D+'/index.html';fs.writeFileSync(h,fs.readFileSync(h,'utf8').replace('<title>','<title>NEW '));
 await p.reload();await p.waitForTimeout(7000);let t=await p.title();if(!t.startsWith('NEW')){await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));await p.waitForTimeout(3000);t=await p.title()}
 ok('new version shows without a second visit',t.startsWith('NEW'),t);ok('progress kept',await p.evaluate(()=>S.all));await b.close()});
