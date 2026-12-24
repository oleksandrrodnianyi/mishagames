from lib import *
import sys
O='#ff7a1f';OD='#e85a0c';CR='#fff0dc';BR='#4a2116';K='#1d1220'
HOLD=None
def wear(kind):
    if kind=='tophat':
        cyl((0,.05,3.62),.86,.1,'#5b2fb0',bev=.04);cyl((0,.05,4.05),.55,.85,'#5b2fb0',r2=.62,bev=.05);cyl((0,.05,3.76),.575,.2,'#ffc933',r2=.59,bev=.02)
    if kind=='crown':
        cyl((0,.05,3.72),.62,.32,'#ffc31f',bev=.04,metal=.55,rough=.25)
        for i in range(8):
            a=i*math.pi/4;cyl((.6*math.cos(a),.05+.6*math.sin(a),4.0),.2,.5,'#ffc31f',r2=.03,bev=0,metal=.55,rough=.25);ball((.6*math.cos(a),.05+.6*math.sin(a),4.27),.085,['#ff3b5c','#2f9bff'][i%2],rough=.15)
    if kind=='cap':
        ball((0,.08,3.42),(.9,.86,.62),'#ff3d4f');ball((0,-.62,3.42),(.72,.62,.09),'#ffffff',rot=(14,0,0));ball((0,.08,4.05),.1,'#ffffff')
    if kind=='party':
        cyl((0,.05,4.15),.52,1.25,'#25b7ff',r2=.03,bev=.0)
        for i in range(12):
            a=i*2.4;z=3.65+i*.075;r=.52*(1-(z-3.525)/1.25)+.0;ball((r*math.cos(a),.05+r*math.sin(a),z),.07,['#ffd21f','#ff5d8f','#ffffff'][i%3])
        ball((0,.05,4.82),.17,'#ffd21f')
    if kind=='glasses':
        for s in(-1,1):tor((s*.46,-1.03,2.72),.34,.055,'#2f86f0',rot=(84,0,s*14))
        tube([(-.13,-1.17,2.76),(0,-1.2,2.8),(.13,-1.17,2.76)],.05,'#2f86f0')
    if kind=='sunglasses':
        for s in(-1,1):ball((s*.45,-1.0,2.72),(.38,.1,.3),'#181020',rot=(0,0,s*14),rough=.08,coat=1)
        tube([(-.2,-1.14,2.8),(0,-1.18,2.82),(.2,-1.14,2.8)],.05,'#181020')
    if kind=='bow':
        for s in(-1,1):ball((s*.3,-.82,1.5),(.32,.14,.24),'#ff3d85',rot=(0,s*-14,0))
        ball((0,-.9,1.5),.14,'#ff86b2')
    if kind=='scarf':
        tor((0,-.02,1.56),.62,.2,'#12b5ae',rot=(6,0,0));box((.32,-.82,1.1),(.34,.14,.8),'#12b5ae',.07,rot=(-6,8,0));
        for z in(.95,1.2):box((.32+(z-1.1)*.12,-.9,z),(.36,.04,.09),'#ffffff',.02,rot=(-6,8,0))
    if kind=='beads':
        for i in range(16):
            a=math.pi*(1.06+i*.88/15);ball((.66*math.cos(a),.05+.78*math.sin(a),1.5-.16*abs(math.sin(a))),.11,['#ff5d8f','#ffd21f','#35c6ff','#7be05a'][i%4],rough=.2)
def fox(m='happy'):
    # тело
    ball((0,.05,.86),(.72,.64,.86),O);ball((0,-.2,.82),(.5,.46,.66),CR)
    for s in(-1,1):
        ball((s*.36,-.32,.16),(.27,.4,.19),BR)
        if m=='wave' and s==1:tube([(.55,-.1,1.25),(1.0,-.2,1.5),(1.22,-.3,2.0)],[.2,.18,.17],O);ball((1.25,-.32,2.08),.2,BR)
        else:tube([(s*.55,-.1,1.25),(s*.86,-.24,.95),(s*.74,-.46,.62)],[.2,.18,.17],O);ball((s*.72,-.5,.55),.19,BR)
    tube([(.2,.5,.4),(.95,.8,.35),(1.5,.7,.95),(1.55,.55,1.6)],[.14,.36,.46,.3],O);ball((1.53,.53,1.86),(.29,.29,.42),CR,rot=(0,-4,0))
    # голова
    ball((0,0,2.62),(1.18,1.0,.98),O)
    for s in(-1,1):
        cyl((s*.74,.02,3.55),.42,.95,O,r2=.05,rot=(0,s*20,0),bev=.05);cyl((s*.73,-.16,3.5),.26,.66,BR,r2=.03,rot=(4,s*20,0),bev=0)
        ball((s*.52,-.42,2.3),(.6,.56,.46),CR,rot=(0,0,0));ball((s*.8,-.8,2.36),(.17,.12,.11),'#ff9d86',rot=(0,0,s*32))
        if m=='sleep':tube([(s*.46-.17,-.93,2.72),(s*.46,-.99,2.62),(s*.46+.17,-.93,2.72)],.035,K,rough=.2)
        else:
            ball((s*.44,-.86,2.72),(.17,.13,.22),K,rough=.06,coat=1);ball((s*.44+.06,-.985,2.81),.055,'#ffffff',emit=1.2);ball((s*.44-.05,-.985,2.64),.028,'#ffffff',emit=.8)
    ball((0,-.86,2.3),(.42,.42,.29),CR);ball((0,-1.26,2.42),(.15,.1,.11),K,rough=.08,coat=1)
    if m=='eat':ball((0,-1.13,2.13),(.17,.14,.15),'#8c1f33');ball((0,-1.2,2.07),(.1,.09,.06),'#ff7d92')
    elif m=='sleep':ball((0,-1.22,2.17),.055,'#8c1f33')
    else:
        for s in(-1,1):tube([(0,-1.27,2.25),(s*.09,-1.27,2.17),(s*.2,-1.2,2.22)],.024,K)
def lights():
    sun((48,-18,-28),2.6,20);area((-4,-6,5),(0,0,2),5,260,'#fff4e4');area((4,3,6),(0,0,2.4),3,300,'#bfe3ff')
def shot(name,sp=40,w=560,h=700):cam((0,-12,3.1),(0,0,2.38),ortho=5.35);render(name,w,h,True,sp)
if __name__=='__main__':
    for n in sys.argv[1:]:
        reset();lights()
        if n.startswith('w_'):
            fox();
            for o in list(bpy.data.objects):
                if o.type in('MESH','CURVE'):o.is_holdout=True
            wear(n[2:])
        else:fox(n)
        shot('fox_'+n)
