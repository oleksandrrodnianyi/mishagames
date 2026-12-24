# Builds the installable copy (PWA) into ./dist and zips it. Run: python3 pack.py
import os,json,shutil,hashlib,zipfile
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__));D=R+'/dist'
shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
for n in('a','js'):shutil.copytree(f'{R}/{n}',f'{D}/{n}')
for n in('style.css','CREDITS.txt'):shutil.copy(f'{R}/{n}',D)
fox=Image.open(R+'/a/fox_happy.webp').convert('RGBA');fox=fox.crop(fox.getbbox())
for s in(180,192,512):
    bg=Image.open(R+'/a/bg_meadow.webp').convert('RGB');c=min(bg.size);bg=bg.crop(((bg.width-c)//2,0,(bg.width+c)//2,c)).resize((s,s),3).convert('RGBA')
    k=s*1.22/fox.height;f=fox.resize((int(fox.width*k),int(fox.height*k)),3);t=f.crop((0,0,f.width,int(f.height*.2))).getbbox();x=s//2-(t[0]+t[2])//2;y=int(s*.09);l=Image.new('RGBA',(s,s));l.paste(f,(x,y));bg.alpha_composite(l)
    bg.convert('RGB').save(f'{D}/icon-{s}.png')
h=open(R+'/index.html').read().replace('<!--PWA-->','<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icon-180.png">\n<link rel="icon" href="icon-192.png">')
h=h.replace('</body>',"<script>if('serviceWorker' in navigator&&/^http/.test(location.protocol)){const had=!!navigator.serviceWorker.controller;navigator.serviceWorker.register('sw.js').then(r=>document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update().catch(()=>{})})).catch(()=>{});navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!had||window.NEWV)return;window.NEWV=true;if(!cur&&$('#dlg').hidden){flush();location.reload()}})}</script>\n</body>")
open(D+'/index.html','w').write(h)
json.dump(dict(name='Fox ABC games',short_name='Fox ABC',lang='en',start_url='./',scope='./',display='fullscreen',background_color='#58bdf5',theme_color='#58bdf5',icons=[dict(src=f'icon-{s}.png',sizes=f'{s}x{s}',type='image/png') for s in(192,512)]),open(D+'/manifest.webmanifest','w'),indent=1)
fs=sorted(os.path.relpath(os.path.join(r,f),D) for r,_,q in os.walk(D) for f in q);key=hashlib.md5(b''.join(open(D+'/'+f,'rb').read() for f in fs)).hexdigest()[:8]
sw="""/* Keeps every file on the device so the games work with no internet. */
const C='fox-%s',F=%s;
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('fox-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method==='GET')e.respondWith(caches.match(e.request.mode==='navigate'?'./':e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
"""%(key,json.dumps(['./']+[f for f in fs if f not in('index.html','CREDITS.txt')],separators=(',',':')))
open(D+'/sw.js','w').write(sw)
z=zipfile.ZipFile(R+'/fox-abc-games.zip','w',zipfile.ZIP_DEFLATED)
for r,_,q in os.walk(D):
    for f in q:p=os.path.join(r,f);z.write(p,os.path.relpath(p,D))
z.close();print(len(fs)+1,'files',os.path.getsize(R+'/fox-abc-games.zip')//1024,'KB')
