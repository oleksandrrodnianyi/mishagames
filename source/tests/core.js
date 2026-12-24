const {start,page,game,rect,ok,main,SH}=require('./common.js');
main(async()=>{const {b,c,p,log}=await start({w:1180,h:820});await p.screenshot({path:SH+'home.png'});
 // two tabs
 await game(p,'words',1);const p2=await c.newPage();await p2.goto(process.env.BASE);await p2.waitForTimeout(400);
 await p2.evaluate(()=>{location.hash='count'});await p2.waitForTimeout(900);await p2.evaluate(()=>{done(null)});await p2.waitForTimeout(500);
 await p.evaluate(()=>{dirty=true;flush()});await p.close({runBeforeUnload:true});await p2.waitForTimeout(300);
 const st=await p2.evaluate(()=>JSON.parse(localStorage.foxabc));ok('old tab keeps progress',st.stars===1&&st.lv.count.done[1]===1,JSON.stringify(st).slice(0,150));
 await p2.screenshot({path:SH+'win.png'});ok('win next',await p2.evaluate(()=>LV('count').cur)===2);
 await p2.click('#bk');await p2.waitForTimeout(300);ok('home works on win card',await p2.evaluate(()=>!$('#home').hidden));
 // gate
 await p2.click('#par');await p2.waitForTimeout(100);await p2.screenshot({path:SH+'gate.png'});ok('gate shown',await p2.evaluate(()=>!!$('.keyp')&&!$('#o1')));
 const pass=async q=>{const [a,b2]=await q.evaluate(()=>$('.sum').textContent.match(/\d+/g).map(Number));for(const d of String(a*b2))await q.click(`[data-n="${d}"]`);await q.click('[data-n="OK"]')};
 await p2.click('[data-n="1"]');await p2.click('[data-n="OK"]');ok('wrong sum stays',await p2.evaluate(()=>!$('#o1')));await pass(p2);ok('settings open',await p2.evaluate(()=>!!$('#o1')));await p2.screenshot({path:SH+'grown.png'});
 await p2.click('#mv');const code=await p2.inputValue('#tx');await p2.screenshot({path:SH+'move.png'});await p2.click('#ok2');await p2.click('#rs');await p2.screenshot({path:SH+'wipe.png'});await p2.click('#yes');await p2.waitForTimeout(400);
 ok('reset',await p2.evaluate(()=>S.stars===0&&!Object.values(S.lv).some(q=>Object.keys(q.done).length)));
 ok('restore by code',await p2.evaluate(c=>unpack(c)&&S.stars===1&&LV('count').done[1]===1,code));
 await p2.keyboard.press('Tab');await p2.click('#par');await p2.keyboard.press('Escape');ok('escape closes',await p2.evaluate(()=>$('#dlg').hidden));
 // broken data
 await p2.evaluate(()=>{removeEventListener('pagehide',flush);dirty=false;localStorage.foxabc=JSON.stringify({v:2,stars:'x',lv:{words:{cur:5},count:null,pop:{cur:'a',done:{1:1,500:1}}},art:{a:3,b:{0:'"><img>'}},draw:7,hat:'zzz'})});await p2.reload();await p2.waitForTimeout(400);
 ok('broken data fixed',await p2.evaluate(()=>S.stars===0&&S.lv.words.cur===5&&S.lv.pop.cur===1&&!S.lv.count.done[1]&&S.hat===''&&S.draw===''),await p2.evaluate(()=>JSON.stringify(S)));
 // dialog closes on back, pause
 await game(p2,'race',1);await p2.click('#lvb');await p2.waitForTimeout(200);await p2.screenshot({path:SH+'levels.png'});await p2.evaluate(()=>history.back());await p2.waitForTimeout(300);ok('dialog closed by Back',await p2.evaluate(()=>$('#dlg').hidden&&!$('#home').hidden));
 // idle repeat and hint
 await p2.evaluate(()=>{window.SAID=[]});await p2.mouse.click(5,400);await game(p2,'words',3);await p2.waitForTimeout(25000);const said=await p2.evaluate(()=>SAID.map(s=>s[0]));ok('idle repeats',said.length>=3,said.join('|'));
 ok('hint lights up',await p2.evaluate(()=>{showHint();return $('.hnt')?.dataset.k===G.k}));await p2.screenshot({path:SH+'hint.png'});
 // keeps the round
 await p2.evaluate(()=>{$(`[data-k="${G.k}"]`).click()});await p2.waitForTimeout(200);await p2.click('#bk');await p2.waitForTimeout(200);await p2.evaluate(()=>location.hash='words');await p2.waitForTimeout(500);ok('round kept',await p2.evaluate(()=>pipK===1));
 // next unfinished
 ok('next unfinished',await p2.evaluate(()=>{for(let i=1;i<=20;i++)LV('words').done[i]=1;return nextLevel('words',2,100)===21}));
 console.log(log);await b.close();
 // resting finger
 const t=await start({w:1180,h:820,touch:true}),q=t.p;await game(q,'words',4);const cd=await q.context().newCDPSession(q),te=(type,pts)=>cd.send('Input.dispatchTouchEvent',{type,touchPoints:pts});
 await te('touchStart',[{x:20,y:790,id:1}]);await q.waitForTimeout(100);const r=await q.evaluate(()=>{const r=$(`[data-k="${G.k}"]`).getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]});
 await te('touchStart',[{x:20,y:790,id:1},{x:r[0],y:r[1],id:2}]);await te('touchEnd',[{x:r[0],y:r[1],id:2}]);await q.waitForTimeout(250);ok('second hand counts',await q.evaluate(()=>pipK===1));
 const h=await rect(q,'#bk');await te('touchStart',[{x:20,y:790,id:1},{x:h.x,y:h.y,id:3}]);await te('touchEnd',[{x:h.x,y:h.y,id:3}]);await q.waitForTimeout(250);ok('home with resting finger',await q.evaluate(()=>!$('#home').hidden));await te('touchEnd',[]);
 await q.waitForTimeout(300);await q.tap('.gm[data-g="count"]');await q.waitForTimeout(500);ok('single tap once',await q.evaluate(()=>location.hash==='#count'));
 await q.evaluate(()=>{window.n=0;$('#stage').addEventListener('click',()=>n++)});await q.touchscreen.tap(500,300);await q.waitForTimeout(300);ok('one click per tap',await q.evaluate(()=>n===1),await q.evaluate(()=>n));console.log(t.log);await t.b.close();
});
