// node shots.js "id:lv,id:lv" WxH [tag]: opens levels, takes pictures, joins them in a sheet, reports errors
const {start,page,game,ok,main,SH}=require('./common.js');const [,,list,size='1180x820',tag='s']=process.argv,[w,h]=size.split('x').map(Number);
main(async()=>{const {b,p,log}=await start({w,h,touch:w<700});await p.evaluate(()=>{S.all=true});const fs=require('fs');const shots=[];
 for(const q of list.split(',')){const[id,l]=q.split(':');await game(p,id,+l);const f=SH+`${tag}_${id}_${l}.png`;await p.screenshot({path:f});shots.push([q,fs.readFileSync(f).toString('base64')])}
 console.log(log.join('\n'),'MISS:',await p.evaluate(()=>[...(window.MISS||[])].join('|')));
 const cols=Math.min(shots.length,w>h?3:5);const s=await b.newPage({viewport:{width:1800,height:100}});
 await s.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(${cols},1fr);gap:6px;font:16px sans-serif">${shots.map(([q,d])=>`<div>${q}<img style="width:100%" src="data:image/png;base64,${d}"></div>`).join('')}`);
 await s.waitForTimeout(300);await s.screenshot({path:SH+tag+'.png',fullPage:true});await b.close()});
