from lib import *
from fox import *
import sys
def L():
    sun((48,-18,-28),2.6,20);area((-4,-6,5),(0,0,1),5,240,'#fff4e4');area((4,3,6),(0,0,1),3,260,'#bfe3ff')
def front(n,ort,z=0,w=320,h=320,sp=36):cam((0,-12,z+.6),(0,0,z),ortho=ort);render(n,w,h,True,sp)
def flat(n,ort,z=0,w=320,h=320,x=0,sp=40):cam((x,-12,z),(x,0,z),ortho=ort);render(n,w,h,True,sp)
def top(n,ort,w=256,h=256,sp=36):cam((0,0,12),(0,.0001,0),ortho=ort);render(n,w,h,True,sp)
def run(f):
    reset();sun((48,-18,-28),2.6,20);area((-4,-6,5),(0,0,2),5,260,'#fff4e4');area((4,3,6),(0,0,2),3,300,'#bfe3ff')
    e=D.objects.new('e',None);C.scene.collection.objects.link(e);before=set(D.objects)
    j=f=='j';p=0 if j else f/6*2*math.pi
    ball((0,.05,1.0),(.66,.62,.8),O);ball((0,-.22,.96),(.46,.44,.6),CR)
    for s in(-1,1):
        q=p+(0 if s>0 else math.pi);fy=-.62*math.sin(q) if not j else(-.75 if s>0 else .7);fz=.17+max(0,math.cos(q))*.42 if not j else .42
        tube([(s*.3,.05,.62),(s*.33,fy*.55-.1,.42+fz*.35),(s*.33,fy,fz+.08)],[.2,.17,.15],OD);ball((s*.33,fy-.12,fz),(.23,.36,.17),BR,rot=((-25 if j else -40*math.sin(q)*.6),0,0))
        ay=.6*math.sin(q) if not j else -.5;tube([(s*.55,0,1.35),(s*.8,ay*.5,1.1 if not j else 1.6),(s*.72,ay-.2,.95 if not j else 2.0)],[.18,.16,.15],O);ball((s*.72,ay-.24,.93 if not j else 2.04),.18,BR)
    w=.12*math.sin(p*2);tube([(0,.5,.6),(0,1.1,.6+w),(0,1.65,.95+w),(0,1.95,1.5+w)],[.16,.36,.46,.3],O);ball((0,2.02,1.76+w),(.28,.28,.38),CR,rot=(-20,0,0))
    b=.05*math.cos(p*2) if not j else .05
    h0=set(D.objects);head(b);
    for o in D.objects:
        if o!=e and o.parent is None and o.type in('MESH','CURVE'):o.parent=e
    e.rotation_euler=(0,0,math.radians(62));e.location=(-.1,0,0)
    cam((0,-12,2.3),(0,0,1.95),ortho=4.7);render('run_%s'%f,300,300,True,30)
def head(b=0):
    n=set(D.objects)
    ball((0,0,2.62),(1.18,1.0,.98),O)
    for s in(-1,1):
        cyl((s*.74,.02,3.55),.42,.95,O,r2=.05,rot=(0,s*20,0),bev=.05);cyl((s*.73,-.16,3.5),.26,.66,BR,r2=.03,rot=(4,s*20,0),bev=0)
        ball((s*.52,-.42,2.3),(.6,.56,.46),CR);ball((s*.8,-.8,2.36),(.17,.12,.11),'#ff9d86',rot=(0,0,s*32))
        ball((s*.44,-.86,2.72),(.17,.13,.22),K,rough=.06,coat=1);ball((s*.44+.06,-.985,2.81),.055,'#ffffff',emit=1.2)
    ball((0,-.86,2.3),(.42,.42,.29),CR);ball((0,-1.26,2.42),(.15,.1,.11),K,rough=.08,coat=1)
    for s in(-1,1):tube([(0,-1.27,2.25),(s*.09,-1.27,2.17),(s*.2,-1.2,2.22)],.024,K)
    for o in set(D.objects)-n:o.location.z+=b
def P_run():
    for f in(0,1,2,3,4,5,'j'):run(f)
def P_tiles():
    reset();L()
    for i in range(-3,4):
        box((i*2,0,-1.1),(2.0,2,2.4),'#b8713a',0,rough=.8,coat=0)
        for x,z,r in((-.6,-.7,.2),(.35,-1.15,.26),(-.2,-1.75,.18),(.7,-1.85,.2),(-.8,-1.5,.13)):ball((i*2+x,-1,z),(r,.08,r*.75),'#d08c50',rough=.8)
        for x,r in((-.75,.3),(-.25,.38),(.25,.28),(.75,.36)):ball((i*2+x,-.85,-.05),(.33,.35,r),'#58c43c',rough=.7)
    box((0,0,.03),(14,2.1,.3),'#6bdb4a',.12,rough=.7);flat('t_ground',2.0,-.82,256,256)
    reset();L();box((0,0,0),(1.9,1.4,1.9),'#ffa53a',.18)
    for x in(-.6,.6):
        for z in(-.6,.6):ball((x,-.7,z),.13,'#ffe0a3')
    box((0,-.66,0),(.95,.12,.95),'#ffbf66',.1);flat('t_brick',2.0,0,192,192)
    for o,c1,c2 in(('t_gift','#ff4d8d','#ffd21f'),('t_open','#b7a6c9','#e2d7ee')):
        reset();L();box((0,0,-.1),(1.75,1.4,1.6),c1,.14);box((0,0,.62),(1.92,1.5,.42),c1,.1);box((0,-.05,-.05),(.36,1.52,1.82),c2,.05);ball((-.3,-.1,1.0),(.34,.16,.2),c2,rot=(0,24,0));ball((.3,-.1,1.0),(.34,.16,.2),c2,rot=(0,-24,0));flat(o,2.4,.12,208,208)
    reset();L();box((0,0,0),(5.9,1.4,.62),'#ff5a4a',.26)
    for x in(-2,0,2):ball((x,-.68,0),.16,'#ffffff')
    flat('t_plank',6.0,0,576,96)
    reset();L();cyl((0,0,0),1.0,.34,'#ffc21f',rot=(90,0,0),bev=.12,metal=.35,rough=.28);cyl((0,-.13,0),.76,.14,'#ffe27a',rot=(90,0,0),bev=.05,metal=.1,rough=.4);flat('coin',2.15,0,192,192)
    reset();L();cyl((0,0,0),1.0,.34,'#f4f6ff',rot=(90,0,0),bev=.12,rough=.3);cyl((0,-.13,0),.76,.14,'#ffffff',rot=(90,0,0),bev=.05);flat('coinw',2.15,0,192,192)
def P_house():
    reset();L();box((0,0,1),(2.7,2,2),'#ffe9c9',.1);
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=2.35,radius2=.15,depth=1.6,location=(0,0,2.75),rotation=(0,0,math.pi/4));fin(C.object if False else bpy.context.object,'#ff5148')
    for p in bpy.context.object.data.polygons:p.use_smooth=False
    b=bpy.context.object.modifiers.new('b','BEVEL');b.width=.12;b.segments=4
    box((-.55,-1.0,.6),(.75,.12,1.2),'#9a5b2e',.1);cyl((-.55,-1.0,1.2),.375,.12,'#9a5b2e',rot=(90,0,0),bev=.02);ball((-.32,-1.1,.62),.06,'#ffd21f');box((.65,-1.0,1.1),(.85,.12,.8),'#ffffff',.06);box((.65,-1.05,1.1),(.65,.08,.6),'#6fd0ff',.03,emit=.3);box((.8,.2,3.2),(.4,.4,1.0),'#d9574a',.06)
    front('house',4.6,1.95,400,400)
    for nm,lit in(('win_lit',1),('win_dark',0)):
        reset();L() if lit else(sun((48,-18,-28),1.3,20,'#b9c6ff'),area((-4,-6,5),(0,0,1),5,90,'#b9c6ff'))
        c=['#ff9a5c','#7a6fc0'][1-lit];box((0,.4,1.3),(2.7,1.2,2.7),c,.18);bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=2.35,radius2=.15,depth=1.35,location=(0,.4,3.25),rotation=(0,0,math.pi/4));o=fin(bpy.context.object,'#e8484f' if lit else '#4a4796')
        for p in o.data.polygons:p.use_smooth=False
        b=o.modifiers.new('b','BEVEL');b.width=.12;b.segments=4
        cyl((0,-.2,1.35),1.02,.2,'#ffffff' if lit else '#9b95d6',rot=(90,0,0),bev=.06);cyl((0,-.28,1.35),.86,.12,'#ffe88a' if lit else '#23265c',rot=(90,0,0),bev=.02,emit=1.0 if lit else .05);front(nm,4.4,2.1,320,360)
def P_snail():
    reset();L();ball((-.1,0,.22),(1.05,.42,.24),'#ffd890');tube([(-.8,0,.3),(-1.0,0,.75),(-1.0,0,1.0)],[.26,.22,.24],'#ffd890');
    for y in(-.16,.16):tube([(-1.02,y,1.1),(-1.12,y*1.3,1.45)],.045,'#ffd890');ball((-1.13,y*1.3,1.5),.12,'#ffffff');ball((-1.2,y*1.3-.05,1.5),.06,K)
    ball((-1.14,-.2,.92),.05,K);cyl((.2,0,.95),.78,.62,'#8e5cf0',rot=(90,0,0),bev=.25)
    pts=[(.2+math.cos(a)*(.62-a*.05),-.36,.95+math.sin(a)*(.62-a*.05)) for a in[i*.5 for i in range(22)]];tube(pts,.075,'#cdb4ff');flat('snail',2.9,.72,288,192)
def P_snake():
    for c,d,n in(('#8e5cf0','#ffd21f','v'),('#ff5d6c','#ffe27a','r'),('#1fb5c9','#ffffff','b')):
        reset();sun((25,-20,-28),2.7,20);area((-4,-4,8),(0,0,0),5,260);ball((0,0,0),(1,1,.8),c,rough=.25,coat=.5);ball((0,0,.66),(.42,.42,.18),d,rough=.3);top('sn_'+n,2.1,160,160)
        reset();sun((25,-20,-28),2.7,20);area((-4,-4,8),(0,0,0),5,260);ball((0,0,0),(1.15,1.0,.85),c,rough=.25,coat=.5);tube([(1.0,0,.0),(1.42,0,.0)],.05,'#ff3b5c')
        for s in(-1,1):ball((.42,s*.5,.62),.36,'#ffffff',rough=.1);ball((.58,s*.5,.86),.19,K,rough=.05,coat=1);ball((.6,s*.5-.07,1.03),.055,'#ffffff',emit=1.5);tube([(1.42,0,0),(1.6,s*.12,0)],.04,'#ff3b5c')
        cam((.22,0,12),(.22,.0001,0),ortho=3.0);render('sh_'+n,240,240,True,36)
def P_balloon():
    for n,c in(('r','#ff3b55'),('y','#ffc21f'),('g','#3fcf5f'),('v','#9a5cff'),('b','#2f9bff'),('p','#ff7ab8')):
        reset();L();ball((0,0,.2),(1.0,1.0,1.16),c,rough=.12,coat=.9,sss=.3);cyl((0,0,-1.02),.16,.22,c,r2=.04);front('bal_'+n,2.5,.02,232,240)
def P_car():
    reset();L()
    e=D.objects.new('e',None);C.scene.collection.objects.link(e);c='#ff3b4a'
    box((0,0,.62),(3.6,1.6,.62),c,.28);box((-.25,0,1.12),(1.75,1.35,.72),'#7fd4ff',.26,rough=.08,coat=1);box((-.25,0,1.48),(1.55,1.3,.2),c,.1);box((.1,0,.96),(3.0,.4,.14),'#ffffff',.04)
    for x in(-1.1,1.15):
        for y in(-.78,.78):cyl((x,y,.4),.44,.34,'#2a2430',rot=(90,0,0),bev=.1);cyl((x,y*1.12,.4),.22,.3,'#ffd21f',rot=(90,0,0),bev=.05)
    for y in(-.5,.5):ball((1.76,y,.72),.17,'#fff6c0',emit=.8)
    box((-1.72,0,1.12),(.3,1.6,.12),'#ffffff',.05)
    for y in(-.6,.6):box((-1.7,y,.98),(.16,.14,.3),'#ffffff',.04)
    cam((-1.2,-11,6.5),(0,0,.72),ortho=4.4);render('car',352,240,True,40)
    for n,c in(('cone','#ff7a1f'),('crate','#d99657')):
        reset();L()
        if n=='cone':box((0,0,.08),(1.5,1.5,.18),c,.08);cyl((0,0,.95),.55,1.7,c,r2=.1);cyl((0,0,.8),.425,.36,'#ffffff',r2=.33,bev=.0);cam((0,-11,6.5),(0,0,.8),ortho=2.4);render(n,176,200,True,36)
def P_crate():
    reset();L();box((0,0,.75),(1.5,1.5,1.5),'#d99657',.08)
    for z in(.12,1.38):box((0,-.74,z),(1.56,.14,.26),'#f0b878',.05);box((0,0,1.5),(1.3,1.3,.06),'#e8a867',.03)
    for x in(-.65,.65):box((x,-.74,.75),(.26,.14,1.5),'#f0b878',.05)
    box((0,-.76,.75),(.22,.1,1.5),'#c98244',.04,rot=(0,45,0));cam((0,-11,6.5),(0,0,.75),ortho=2.4);render('crate',176,200,True,36)
def P_food():
    reset();sun((30,-20,-28),2.7,20);area((-4,-4,8),(0,0,0),5,240)
    cyl((0,0,0),2.0,.26,'#e09a4e',bev=.12);tor((0,0,.16),1.86,.2,'#e8a75c');cyl((0,0,.16),1.72,.1,'#e8402f',bev=.03);cyl((0,0,.22),1.6,.1,'#ffd55c',bev=.05,rough=.35)
    r=random.Random(3)
    for i in range(26):a=r.random()*6.3;q=1.5*math.sqrt(r.random());ball((q*math.cos(a),q*math.sin(a),.26),(r.uniform(.12,.34),r.uniform(.1,.26),.05),r.choice(['#ffe48a','#ffcb3d','#fff0b0']),rough=.4)
    cam((0,-3.2,12),(0,0,0),ortho=4.4);render('pizza',560,540,True,44)
    reset();L();cyl((0,0,0),.05,2.6,'#e8a552',r2=.9,bev=0,rough=.7)
    for k in range(-5,6):
        for s in(-1,1):
            pts=[]
            for t in range(9):z=-1.2+t*2.45/8;rr=.05+.85*(z+1.3)/2.6+.012;a=-math.pi/2+k*.52+s*(t-4)*.11;pts.append((rr*math.cos(a),rr*math.sin(a),z))
            tube(pts,.028,'#c47d2e')
    tor((0,0,1.28),.88,.12,'#e8a552');front('cone_ice',3.0,.05,240,320)
    for n,c in(('red','#ff4d6d'),('yellow','#ffd21f'),('green','#6fdc82'),('blue','#4aa8ff'),('pink','#ffa3cf'),('brown','#8f5430')):
        reset();L();ball((0,0,.1),(1,1,.9),c,rough=.55)
        for i in range(11):a=i*.571;ball((.88*math.cos(a),.88*math.sin(a),-.42+.06*math.sin(i*2.2)),(.3,.3,.22),c,rough=.55)
        front('sc_'+n,2.5,0,256,220,30)
def P_kids():
    for n,sk,sh,ey in(('a','#ffcfa3','#25b7c9','#1d1220'),('b','#a8653c','#ff7a4a','#1d1220'),('c','#ffe0c2','#8e5cf0','#1f6fd0')):
        reset();L();ball((0,0,0),(1.0,.92,1.0),sk,sss=.3)
        for s in(-1,1):
            ball((s*.98,.05,-.08),(.2,.16,.24),sk);ball((s*.37,-.84,.04),(.14,.1,.18),ey,rough=.06,coat=1);ball((s*.37+.05,-.94,.12),.045,'#ffffff',emit=1.2);ball((s*.58,-.74,-.26),(.17,.08,.11),'#ff8f86');tube([(s*.37-.13,-.86,.33),(s*.37,-.9,.38),(s*.37+.13,-.85,.33)],.03,'#6b3b22')
        ball((0,-.94,-.12),(.09,.09,.08),sk);tube([(-.24,-.83,-.36),(0,-.87,-.5),(.24,-.83,-.36)],.045,'#b3263a')
        cyl((0,.1,-1.05),.3,.5,sk);ball((0,.15,-2.0),(1.5,.8,1.0),sh);tor((0,.05,-1.2),.38,.1,'#ffffff');front('kid_'+n,3.4,-.62,480,480)
def P_misc():
    reset();L()
    pts=[];bpy.ops.mesh.primitive_circle_add(vertices=10,radius=1,fill_type='NGON',rotation=(math.pi/2,0,0));o=bpy.context.object
    for i,v in enumerate(o.data.vertices):
        a=math.pi/2+i*math.pi/5;r=1.0 if i%2==0 else .5;v.co=(r*math.cos(a),r*math.sin(a),0)
    m=o.modifiers.new('s','SOLIDIFY');m.thickness=.42;m.offset=0;b=o.modifiers.new('b','BEVEL');b.width=.14;b.segments=5;fin(o,'#ffc21f',rough=.25,coat=.5);flat('star',2.2,.05,160,160)
    o.data.materials[0]=mat('#c9cfe6',.4);flat('star0',2.2,.05,160,160)
    reset();sun((30,-20,-28),2.7,20);area((-4,-4,8),(0,0,0),5,240);
    r=random.Random(2);box((0,0,-.2),(1.86,1.86,.7),'#37a746',.3,rough=.8)
    for i in range(20):ball((r.uniform(-.72,.72),r.uniform(-.72,.72),.16),r.uniform(.2,.34),r.choice(['#3fb54e','#4cc45a','#33a044']),rough=.8)
    ball((.35,.3,.46),.12,'#ff6fa8');ball((-.4,-.3,.46),.1,'#ffffff');cam((0,-2.0,12),(0,0,0),ortho=2.0);render('hedge',176,176,True,36)
    reset();L();box((0,0,0),(2,.5,2.7),'#ff6fae',.24);box((0,-.24,0),(1.6,.08,2.3),'#ff94c6',.12);flat('card',2.8,0,216,280)
def P_burger():
    def go(n,f,w=420,h=200,o=4.4,z=0):reset();L();f();cam((0,-12,2.2),(0,0,z),ortho=o);render(n,w,h,True,34)
    go('bg_bottom',lambda:cyl((0,0,0),1.8,.6,'#e8a04c',bev=.26,rough=.5))
    def tp():
        ball((0,0,-.25),(1.85,1.85,1.15),'#eda549',rough=.35,coat=.4);box((0,0,-1.0),(5,5,1.5),'#ffffff',0).is_holdout=True
        r=random.Random(5)
        for i in range(34):
            a=r.random()*6.28;q=1.3*math.sqrt(r.random());z=-.25+1.15*math.sqrt(max(0,1-(q/1.85)**2));ball((q*math.cos(a),q*math.sin(a),z+.02),(.11,.07,.05),'#fff3cf',rot=(0,0,r.random()*180))
    go('bg_top',tp,420,240,4.4,.15)
    go('bg_meat',lambda:cyl((0,0,0),1.85,.5,'#7a4126',bev=.2,rough=.7))
    go('bg_cheese',lambda:(box((0,0,0),(2.9,2.9,.16),'#ffc21f',.07,rot=(0,0,45)),))
    def le():
        cyl((0,0,0),1.75,.14,'#6fd04a',bev=.05)
        for i in range(22):a=i*.2856;ball((1.8*math.cos(a),1.8*math.sin(a),.08*math.sin(i*2.1)),(.34,.34,.14),['#7fe055','#5cc23c'][i%2],rough=.5)
    go('bg_lettuce',le)
    go('bg_tomato',lambda:[cyl((x,y,0),1.0,.24,'#ff4a3d',bev=.09,rough=.2,coat=.5) for x,y in((-.85,.3),(.85,.3),(0,-.6))])
def prism(pts,c,d=.5,bev=.14,**k):
    """extruded flat shape that faces the camera"""
    me=D.meshes.new('p');me.from_pydata([(x,0,z) for x,z in pts],[],[list(range(len(pts)))]);o=D.objects.new('p',me);C.scene.collection.objects.link(o)
    m=o.modifiers.new('s','SOLIDIFY');m.thickness=d;m.offset=0;b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=5;b.limit_method='ANGLE';b.angle_limit=.5;b.use_clamp_overlap=False;return fin(o,c,**k)
def pillow(pts,d,c,**k):
    """soft cushion shape: rings from the outline to the middle, so concave outlines shade smoothly"""
    N=len(pts);R=[(1,0),(.985,.35),(.95,.62),(.88,.84),(.76,.95),(.5,1),(.2,1)];v=[];f=[];cz=-.12
    for s,h in R:v+=[(x*s,-h*d/2,cz+(z-cz)*s) for x,z in pts]
    v.append((0,-d/2,cz))
    for r in range(len(R)-1):f+=[(r*N+i,r*N+(i+1)%N,(r+1)*N+(i+1)%N,(r+1)*N+i) for i in range(N)]
    f+=[((len(R)-1)*N+i,(len(R)-1)*N+(i+1)%N,len(v)-1) for i in range(N)]
    me=D.meshes.new('p');me.from_pydata(v,[],f);me.update();o=D.objects.new('p',me);C.scene.collection.objects.link(o);return fin(o,c,**k)
def poly(n,r=1,a0=90,sx=1,sz=1):return [(r*sx*math.cos(math.radians(a0-i*360/n)),r*sz*math.sin(math.radians(a0-i*360/n))) for i in range(n)]
def starp(r=1,q=.52):return [((r if i%2==0 else r*q)*math.cos(math.pi/2-i*math.pi/5),(r if i%2==0 else r*q)*math.sin(math.pi/2-i*math.pi/5)) for i in range(10)]
def heartp(k=.058):
    import numpy as np
    q=np.array([(16*math.sin(t)**3*k,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)+2.4)*k) for t in[i*2*math.pi/400+.0001 for i in range(400)]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[q,q[:1]],axis=0).T))];k=np.exp(-.5*(np.arange(-30,31)/11.)**2);k/=k.sum();q=np.c_[[np.convolve(np.r_[q[-30:,i],q[:,i],q[:30,i]],k,'valid') for i in(0,1)]].T;q=np.r_[q,q[:1]];d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];u=np.linspace(0,d[-1],45)[:-1]
    return [(float(np.interp(a,d,q[:,0])),float(np.interp(a,d,q[:,1]))) for a in u]
PALS=(('r','#ff3b55'),('o','#ff8f2e'),('y','#ffc91f'),('g','#3fcf5f'),('b','#2f9bff'),('v','#9a5cff'),('p','#ff7ac0'))
def P_orbs():
    for n,c in PALS:reset();L();ball((0,0,0),1,c,rough=.1,coat=1,sss=.3);flat('o_'+n,2.12,0,176,176)
def P_gems():
    for n,c,p in(('0','#ff3b55',heartp()),('1','#ff8f2e',[(-.82,-.82),(-.82,.82),(.82,.82),(.82,-.82)]),('2','#ffc91f',starp(1.05,.55)),('3','#35c95a',poly(6,1)),('4','#2f9bff',poly(4,1.12)),('5','#9a5cff',poly(3,1.15))):
        reset();L();z=-.25 if n=='5' else 0;o=pillow(p,.7,c,rough=.12,coat=1,sss=.3) if n=='0' else prism(p,c,.7,.2,rough=.12,coat=1,sss=.3);o.location.z=z;flat('gem_'+n,2.35,0,176,176)
def P_bricks():
    for n,c in PALS:
        reset();L();box((0,0,0),(3.9,1.4,1.9),c,.24,rough=.25,coat=.5);box((0,-.66,0),(3.2,.16,1.25),c,.1,rough=.2,coat=.8);flat('k_'+n,4.0,0,256,128)
def P_shapes():
    for n,c,p in(('circle','#ff3b55',poly(48,1)),('square','#2f9bff',[(-.9,-.9),(-.9,.9),(.9,.9),(.9,-.9)]),('triangle','#3fcf5f',poly(3,1.15)),('star','#ffc91f',starp(1.1,.52)),('heart','#ff7ac0',heartp()),('rectangle','#ff8f2e',[(-1.1,-.6),(-1.1,.6),(1.1,.6),(1.1,-.6)]),('oval','#9a5cff',poly(48,1,90,1.1,.68)),('diamond','#1fc3c9',poly(4,1.12,90,.8,1)),('hexagon','#8bd92f',poly(6,1.02)),('pentagon','#c9713a',poly(5,1.06))):
        reset();L();o=(pillow(p,.5,c,rough=.25,coat=.6) if n=='heart' else prism(p,c,.5,.13,rough=.25,coat=.6));o.location.z=-.25 if n=='triangle' else 0;flat('sp_'+n,2.5,0,256,256)
def P_hole():
    for n in('hole','hole_f'):
        reset();L();cyl((0,0,0),1.75,.5,'#b8713a',r2=1.45,bev=.12,rough=.9)
        for i in range(26):
            a=i*2*math.pi/26;ball((1.5*math.cos(a),1.5*math.sin(a),.2),(.36,.36,.26),['#6bdb4a','#58c43c'][i%2],rough=.8)
        cyl((0,0,.24),1.22,.14,'#3a2016',bev=.02,rough=1)
        if n=='hole_f':
            for o in list(D.objects):
                if o.type=='MESH' and o.location.y>.25 and o.location.z>.1:D.objects.remove(o)
            D.objects.remove(D.objects[[o.name for o in D.objects if o.type=='MESH' and o.dimensions.x>2.3 and o.dimensions.x<2.6][0]])
        cam((0,-11,5.2),(0,0,.1),ortho=4.0);render(n,400,220,True,36)
def P_fly():
    reset();L();ball((0,0,.9),(1.75,.78,.72),'#ff3b4a',rough=.2,coat=.7);cyl((1.62,0,.9),.52,.5,'#ffd21f',rot=(0,90,0),bev=.12);ball((2.0,0,.9),.2,'#ffffff')
    box((2.0,-.05,.9),(.09,.2,2.0),'#6b4a3a',.06);box((.1,0,.7),(1.05,4.2,.16),'#ffd21f',.07);tube([(-1.3,0,1.0),(-1.75,0,1.7)],[.34,.18],'#ff3b4a');box((-1.6,0,1.05),(.7,1.7,.12),'#ffd21f',.05);tor((-.05,0,1.42),.5,.1,'#ffffff')
    e=D.objects.new('e',None);C.scene.collection.objects.link(e);b=set(D.objects);head(0)
    for o in set(D.objects)-b:
        if o.parent is None:o.parent=e
    e.rotation_euler=(0,0,math.radians(62));e.scale=(.62,)*3;e.location=(-.05,0,.55)
    for x in(-.5,.9):cyl((x,-.35,.12),.22,.2,'#2a2430',rot=(90,0,0),bev=.05)
    cam((1,-12,3.4),(.1,0,1.35),ortho=4.7);render('plane',420,340,True,44)
    reset();L();box((0,0,0),(1.5,1.2,7.6),'#3fcf5f',.2,rough=.25,coat=.5);box((0,0,3.6),(1.9,1.5,.75),'#58e077',.18,rough=.25,coat=.5);box((-.42,-.6,-.2),(.2,.1,6.6),'#a5f3b4',.05);flat('pipe',8.1,0,120,480)
def P_monster():
    for n in(0,1):
        reset();L();c='#7b5cff';ball((0,0,0),(1.5,1.25,1.4),c,rough=.6,sss=.25)
        r=random.Random(3)
        for i in range(46):
            a=r.uniform(0,6.28);h=r.uniform(-.9,1.0);q=math.sqrt(max(0,1-h*h));p=(1.45*q*math.cos(a),1.2*q*math.sin(a),1.36*h)
            if p[1]<-.55 and abs(p[0])<1.0:continue
            ball(p,.2,'#8d72ff',rough=.7)
        for s in(-1,1):
            ball((s*.46,-1.02,.62),.4,'#ffffff',rough=.1);ball((s*.43,-1.37,.62),.19,K,rough=.05,coat=1);ball((s*.43+.07,-1.53,.7),.055,'#ffffff',emit=1.5);tube([(s*.7,0,1.2),(s*.95,0,1.75)],[.15,.07],'#ffc91f');tube([(s*1.4,-.1,-.1),(s*1.85,-.35,-.45 if n==0 else .35)],[.24,.2],c);ball((s*.62,-.75,-1.3),(.42,.5,.24),'#5f42e0')
        if n:
            ball((0,-1.02,-.36),(.78,.34,.56),'#4a1030');ball((0,-1.2,-.68),(.44,.2,.2),'#ff6f91')
            for x in(-.36,0,.36):box((x,-1.28,-.02),(.24,.12,.24),'#ffffff',.06)
        else:
            tube([(-.62,-1.12,-.26),(0,-1.28,-.5),(.62,-1.12,-.26)],.07,'#4a1030')
            for x in(-.26,.26):box((x,-1.26,-.52),(.2,.1,.2),'#ffffff',.05)
        front('mon_%d'%n,4.3,.05,440,400)
def P_clock():
    reset();L();cyl((0,.1,0),1.5,.5,'#ff5a4a',rot=(90,0,0),bev=.16,rough=.25,coat=.5);cyl((0,-.14,0),1.24,.16,'#ffffff',rot=(90,0,0),bev=.04,rough=.6)
    for s in(-1,1):ball((s*.95,.15,1.38),(.48,.35,.4),'#ffc91f',rot=(0,s*35,0));tube([(s*.8,.1,-1.2),(s*1.1,.1,-1.6)],.14,'#6b4a3a')
    ball((0,.15,1.62),.17,'#ffc91f')
    flat('clock',3.6,.03,560,560)
def P_v3misc():
    reset();L();box((0,0,0),(4.9,1.2,.86),'#ffc91f',.36,rough=.2,coat=.8);box((0,-.55,0),(2.7,.2,.5),'#ffffff',.14);flat('paddle',5.0,0,400,80)
    reset();sun((30,-20,-28),2.7,20);area((-4,-4,8),(0,0,0),5,240);box((0,0,-.2),(1.9,1.9,.6),'#fff1d2',.2,rough=.6);top('tile',2.02,144,144,24)
    reset();sun((30,-20,-28),2.7,20);area((-4,-4,8),(0,0,0),5,240);box((0,0,0),(1.7,1.7,1.4),'#e0a062',.12)
    for a in(-1,1):box((a*.68,0,.62),(.3,1.74,.24),'#f3bf86',.06);box((0,a*.68,.62),(1.74,.3,.24),'#f3bf86',.06)
    box((0,0,.62),(.26,1.7,.16),'#c98244',.04,rot=(0,0,45));cam((0,-2.0,12),(0,0,0),ortho=2.0);render('boxtop',176,176,True,30)
if __name__=='__main__':
    for n in sys.argv[1:]:globals()['P_'+n]()
