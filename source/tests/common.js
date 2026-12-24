const {spawn}=require('child_process');const DIR=process.env.DIR||'/root/v2',PORT=+(process.env.PORT||8300+Math.floor(Math.random()*500));
process.env.BASE=`http://localhost:${PORT}/`;const lib=require('/home/user/qa/tools/lib.js');
const srv=spawn('python3',['-m','http.server',String(PORT),'--directory',DIR],{stdio:'ignore'});const stop=()=>{try{srv.kill()}catch(e){}};process.on('exit',stop);
const up=()=>new Promise(r=>setTimeout(r,700));let bad=0;const ok=(n,c,x='')=>{if(!c)bad++;console.log((c?'ok   ':'FAIL ')+n,x)};
const main=f=>up().then(f).catch(e=>{console.log('ERR',e);bad++}).finally(()=>{console.log(bad?bad+' FAILED':'ALL OK');stop();process.exit(bad?1:0)});
module.exports={...lib,main,ok,PORT,SH:'/home/user/fix/sh/'};
