const {start,page,game,rect,ok,main,SH}=require('./common.js');
main(async()=>{const {b,c,p,log}=await start({touch:true,w:1180,h:820});await game(p,'words',4);const cd=await c.newCDPSession(p),te=(type,pts)=>cd.send('Input.dispatchTouchEvent',{type,touchPoints:pts}).catch(e=>console.log('E',e.message));
await p.evaluate(()=>{window.ev=[];for(const e of['pointerdown','pointerup','pointercancel','click','touchstart','touchend'])addEventListener(e,x=>ev.push(e+':'+(x.pointerId??'')+':'+(x.isPrimary??'')+':'+x.isTrusted),true)});
await te('touchStart',[{x:20,y:790,id:1}]);await p.waitForTimeout(100);await te('touchStart',[{x:20,y:790,id:1},{x:500,y:500,id:2}]);await p.waitForTimeout(100);await te('touchEnd',[{x:20,y:790,id:1}]);await p.waitForTimeout(200);console.log(await p.evaluate(()=>ev.splice(0).join(' ')));
await te('touchEnd',[]);await p.waitForTimeout(200);console.log(await p.evaluate(()=>ev.splice(0).join(' ')));
await te('touchStart',[{x:20,y:790,id:1}]);await p.waitForTimeout(100);await te('touchStart',[{x:20,y:790,id:1},{x:500,y:500,id:2}]);await p.waitForTimeout(100);await te('touchMove',[{x:20,y:790,id:1}]);await p.waitForTimeout(200);console.log(await p.evaluate(()=>ev.splice(0).join(' ')));
await b.close()})
