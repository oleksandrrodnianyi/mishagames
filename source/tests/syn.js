for(const f of ['core','data','games1','games2','games3','games4','main'])try{new Function(require('fs').readFileSync('/root/v2/js/'+f+'.js','utf8'))}catch(e){console.log(f,e.message)}
