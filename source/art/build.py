import json,os,re,glob,shutil,numpy as np,cv2
from PIL import Image
H=os.path.expanduser('~/');A=H+'v2/a/';F=H+'art/fl/package/assets/';FF=H+'art/ff/package/assets/';O=H+'art/out/'
shutil.copy(H+'g/f/package/files/balsamiq-sans-latin-700-normal.woff2',A+'balsamiq.woff2');shutil.copy(H+'art/fr/package/files/fredoka-latin-700-normal.woff2',A+'fredoka.woff2')
m=json.load(open(H+'v2/emoji.json'))
for e,k in m.items():
    p=A+'e/'+k+'.webp'
    if not os.path.exists(p):Image.open(F+k+'.webp').convert('RGBA').save(p,quality=84,method=6)
BG='meadow sky field room room_night play_blue play_pink play_teal play_violet kitchen salon sea hospital night space beach candy shop forest'.split()
for p in glob.glob(O+'*.png'):
    n=os.path.basename(p)[:-4];t=A+('bg_' if n in BG else '')+n+'.webp'
    if os.path.exists(t) and os.path.getmtime(t)>os.path.getmtime(p):continue
    i=Image.open(p)
    if n in BG:
        i.convert('RGB').save(A+'bg_'+n+'.webp',quality=80,method=6);i.convert('RGB').resize((340,int(340*i.height/i.width)),Image.LANCZOS).save(A+'th_'+n+'.webp',quality=78)
    else:i.save(A+n+'.webp',quality=86,method=6)
W=dict(re.findall(r"\['([a-z -]+)','([^']+)'\]",open(H+'v2/js/data.js').read().split('const W=')[0]))
pg=[]
ALL=[w for w in W if w not in('question','queen','nose','ear','fire','ice','box')]
first='fish cat apple car butterfly rocket turtle house flower bear unicorn dinosaur boat whale owl cake robot train penguin elephant snail tractor octopus ladybug strawberry airplane rabbit guitar pig bus'.split()
for w in (first+[w for w in ALL if w not in first])[:99]:
    k=m[W[w]];f=FF+k+'.svg'
    if not os.path.exists(f):f=FF+k.replace('-fe0f','')+'.svg'
    s=open(f).read();ps=[re.search(r' d="([^"]+)"',t).group(1) for t in re.findall(r'<path[^>]+>',s) if ' d="' in t]
    for t in re.findall(r'<circle[^>]+>',s):
        g=lambda a:float(re.search(rf' {a}="([^"]+)"',t).group(1));ps.append(f"M{g('cx')-g('r')} {g('cy')}a{g('r')} {g('r')} 0 1 0 {2*g('r')} 0a{g('r')} {g('r')} 0 1 0 {-2*g('r')} 0z")
    pg.append((w,len(ps),dict(w=w,p=ps)))
print([(a,b) for a,b,_ in pg])
D=[]
def dots(w,n):
    a=np.array(Image.open(F+m[W[w]]+'.webp').convert('RGBA'))[...,3];a=cv2.copyMakeBorder((a>128).astype(np.uint8)*255,8,8,8,8,cv2.BORDER_CONSTANT);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9)))
    c=max(cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype(float)
    lo,hi=1,60
    for _ in range(30):
        e=(lo+hi)/2;q=cv2.approxPolyDP(c.astype(np.float32)[:,None],e,True)[:,0]
        if len(q)>n:lo=e
        else:hi=e
    q=cv2.approxPolyDP(c.astype(np.float32)[:,None],hi,True)[:,0].tolist()
    # split long edges until n points
    def at(p):return int(np.argmin(((c-p)**2).sum(1)))
    while len(q)<n:
        d=[(np.hypot(*(np.array(q[i])-q[(i+1)%len(q)])),i) for i in range(len(q))];_,i=max(d);a0,b0=at(q[i]),at(q[(i+1)%len(q)]);fw=(b0-a0)%len(c);bw=(a0-b0)%len(c);k=(a0+fw//2)%len(c) if fw<=bw else (a0-bw//2)%len(c);q.insert(i+1,c[k].tolist())
    # merge near duplicates
    out=[]
    for p in q:
        if all(np.hypot(p[0]-o[0],p[1]-o[1])>17 for o in out):out.append(p)
    q=np.array(out);i=int(np.argmin(q[:,1]));q=np.roll(q,-i,0)
    if np.cross(np.append(q[1]-q[0],0),np.append(q[2]-q[1],0))[2]<0:q=np.roll(q[::-1],1,0)
    s=.94;D.append(dict(w=w,e=W[w],s=s,p=[[round(.5+((x-8)/256-.5)*s,3),round(.5+((y-8)/256-.5)*s,3)] for x,y in q]))
base=[('egg',6),('pizza',7),('heart',8),('house',9),('star',10),('fish',9),('apple',10),('boat',11),('leaf',12),('moon',11),('car',13),('cat',12),('mushroom',11),('rocket',13),('rabbit',14),('turtle',14),('whale',14),('owl',15),('bear',16),('butterfly',17),('train',18),('duck',18),('dinosaur',20),('elephant',20)]
used=[w for w,_ in base];more=[w for w in ALL+['nose','ear','fire','box'] if w not in used and w not in('ball','orange','moon','sun','cookie')]
for w,n in base+[(w,14+i*9//76) for i,w in enumerate(more[:76])]:dots(w,n)
print([(d['w'],len(d['p'])) for d in D])
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(H+'v2/js/art.js','w').write('/* generated: picture file names, coloring pages, dot-to-dot shapes */\nconst EMO='+J(m)+';\nconst PAGES=[\n'+',\n'.join(J(p[2]) for p in pg)+'];\nconst DOTS=[\n'+',\n'.join(J(d) for d in D)+'];\n')
