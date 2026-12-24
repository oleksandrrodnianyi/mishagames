const s=require('fs').readFileSync('/root/v2/js/data.js','utf8');const m={};new Function('m',s+';m.S=SPELL')(m);const R=eval(require('fs').readFileSync('/root/v2/js/games3.js','utf8').match(/RUDE=(\/.*?\/);/)[1]);
console.log(m.S.map(w=>w[0].toUpperCase()).flatMap(w=>[w,[...w].reverse().join('')]).filter(w=>R.test(w)).map(w=>w+':'+w.match(R)[0]).join(' '))
