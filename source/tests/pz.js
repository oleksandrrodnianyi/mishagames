const {start,game,main,SH}=require('./common.js');
main(async()=>{const {b,p}=await start({w:1180,h:820,touch:false});await p.evaluate(()=>{S.all=true});await game(p,'puzzle',99);
 for(const[w,h]of[[820,1180],[844,390],[390,844]]){await p.setViewportSize({width:w,height:h});await p.waitForTimeout(700);await p.screenshot({path:SH+`pz_${w}.png`});
  console.log(w,await p.evaluate(()=>JSON.stringify([...document.querySelectorAll('#stage .drag')].map(e=>{const r=e.getBoundingClientRect();return[r.left|0,r.top|0,r.right|0,r.bottom|0]}).filter(r=>r[0]<0||r[1]<0||r[2]>innerWidth||r[3]>innerHeight))))}
 await b.close()});
