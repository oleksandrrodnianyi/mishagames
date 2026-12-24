from lib import *
import sys
R=random.Random(4)
W=os.environ.get('Q')
def out(n,w,h,alpha=False,sp=56):
    render(n,int(w*.35) if W else w,int(h*.35) if W else h,alpha,10 if W else sp)
def cloud(x,y,z,s=1,c='#ffffff'):
    for dx,dz,r in((-1.1,0,.62),(-.45,.3,.85),(.4,.42,.95),(1.15,.05,.68),(0,-.1,.8)):ball((x+dx*s,y,z+dz*s),(r*s,r*s*.8,r*s*.82),c,rough=.9,sss=.3,coat=0,emit=.12)
def tree(x,y,z=0,s=1,c='#43b83c',fruit='#ff3b4a'):
    cyl((x,y,z+.7*s),.2*s,1.5*s,'#9a5b2e',r2=.15*s)
    for dx,dy,dz,r in((0,0,2.1,.95),(-.6,-.1,1.75,.65),(.62,-.1,1.8,.68),(.1,-.35,2.65,.62)):ball((x+dx*s,y+dy*s,z+dz*s),r*s,c,rough=.75)
    if fruit:
        for dx,dz in((-.5,1.7),(.15,2.2),(.65,1.95),(-.2,2.65),(.3,1.6)):ball((x+dx*s,y-.86*s,z+dz*s),.12*s,fruit,rough=.2)
def pine(x,y,z=0,s=1,c='#2fa05a'):
    cyl((x,y,z+.25*s),.16*s,.5*s,'#8a4f28')
    for i in range(3):cyl((x,y,z+(.85+i*.55)*s),(.85-i*.2)*s,.9*s,c,r2=.06*s,bev=.08*s,rough=.7)
def flower(x,y,z=0,s=1,c='#ff6fa8'):
    cyl((x,y,z+.22*s),.03*s,.45*s,'#2f9a3a',bev=0)
    for i in range(5):
        a=i*1.257;ball((x+.13*s*math.cos(a),y-.02,z+.48*s+.13*s*math.sin(a)),(.1*s,.05*s,.1*s),c)
    ball((x,y-.05*s,z+.48*s),.08*s,'#ffd21f')
def bush(x,y,z=0,s=1,c='#3aa845'):
    for dx,r in((-.5,.42),(0,.58),(.5,.45)):ball((x+dx*s,y,z+.25*s),r*s,c,rough=.75)
def ground(c='#6fd04f',y0=0):
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,20,0));return fin(bpy.context.object,c,rough=.85,sss=0,coat=0)
def sky(top='#4db8ff',bot='#d6f3ff'):
    w=bpy.context.scene.world;nt=w.node_tree;bg=nt.nodes['Background'];co=nt.nodes.new('ShaderNodeTexCoord');se=nt.nodes.new('ShaderNodeSeparateXYZ');ra=nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(co.outputs['Generated'],se.inputs[0]);nt.links.new(se.outputs['Z'],ra.inputs[0]);nt.links.new(ra.outputs[0],bg.inputs[0])
    ra.color_ramp.elements[0].color=hx(bot);ra.color_ramp.elements[0].position=.0;ra.color_ramp.elements[1].color=hx(top);ra.color_ramp.elements[1].position=.42;bg.inputs[1].default_value=.95
def room(wall,floor,rug=None,stripe=None,win=True,night=False):
    box((0,5,4),(26,.4,14),wall,0,rough=.9,sss=0,coat=0);box((0,0,-.2),(26,12,.4),floor,0,rough=.5,sss=0);box((0,4.72,.35),(26,.2,.7),'#ffffff',.05)
    if stripe:
        for i in range(-12,13):
            if i%2:box((i*1.0,4.78,5),(.5,.04,9),stripe,0,rough=.9,sss=0,coat=0)
    if rug:ball((0,.6,.02),(4.6,2.3,.09),rug,rough=.95);ball((0,.6,.05),(3.7,1.8,.09),'#fff3df',rough=.95)
    if win:
        x=-5.2;box((x,4.75,4.7),(3.3,.2,3.3),'#ffffff',.12);box((x,4.66,4.7),(2.8,.1,2.8),'#1c2a6b' if night else '#7fd4ff',.05,emit=.15 if night else .55)
        if night:ball((x+.6,4.58,5.4),(.4,.05,.4),'#fff3b8',emit=2)
        else:ball((x+.5,4.58,5.3),(.38,.05,.38),'#ffe14d',emit=1);ball((x-.6,4.6,3.6),(1,.05,.5),'#6fd04f')
        box((x,4.52,4.7),(.12,.1,2.9),'#ffffff',.03);box((x,4.52,4.7),(2.9,.1,.12),'#ffffff',.03)
        for s in(-1,1):
            for j in range(3):ball((x+s*(1.75+j*.22),4.4,4.75),(.2,.16,1.95),'#ff7f9f' if not night else '#8a5fd0',rough=.9)
def shelf(x,z,cs):
    box((x,4.4,z),(3.6,.8,.18),'#d99657',.05)
    for i,c in enumerate(cs):
        px=x-1.3+i*.85
        [lambda:ball((px,4.3,z+.42),.34,c),lambda:box((px,4.3,z+.4),(.6,.6,.6),c,.08),lambda:cyl((px,4.3,z+.46),.36,.75,c,r2=.05),lambda:tor((px,4.3,z+.34),.24,.12,c,rot=(80,0,0))][i%4]()
def S_meadow():
    reset();sky();sun((52,-14,-35),3.1,8);ground('#74d455')
    for x,y,s,c in((-13,26,8,'#8fdf78'),(-2,30,9,'#a3e68e'),(11,25,8,'#86da70'),(20,30,9,'#a3e68e'),(-22,30,9,'#9be388')):ball((x,y,-3),(s*1.3,s*.8,s*.82),c,rough=.9,sss=0)
    for a in((-9,13,1.5),(8.6,11,1.35),(11.5,14,1.6),(-12.5,16,1.7)):tree(a[0],a[1],0,a[2])
    for a in((-5.4,17,1.5),(5,18,1.4),(-7,19,1.7),(3.4,20,1.5)):pine(*a[:2],0,a[2])
    cloud(-9,34,13,2);cloud(4,36,15,2.4);cloud(15,34,11.5,1.8);cloud(-20,36,14,2)
    for i in range(34):flower(R.uniform(-10,10),R.uniform(2,11),0,R.uniform(.8,1.3),R.choice(['#ff6fa8','#ffffff','#ffb21f','#b07bff']))
    for a in((-6,8,1),(6.6,7,1.1),(-9,6,1.2),(3.2,13,1)):bush(*a[:2],0,a[2])
    cam((0,-7,3.6),(0,12,3.2),lens=34);out('meadow',1600,1100)
def S_sky():
    reset();sky('#2f9dff','#bfeaff');sun((45,-20,-30),3.2,8)
    for a in((-8,20,2,2.2),(7,22,5,2.4),(-2,26,9.5,2.2),(10,24,-3,2),(-10,24,-4.5,2.6),(1,20,-6.6,3),(9,20,-8,3),(-8,18,-9,3),(-13,26,8,1.8)):cloud(*a)
    cam((0,-6,0),(0,12,0),lens=32);out('sky',1600,1100)
def S_field():
    reset('#dff3ff',.6);sun((32,-22,-20),3.0,14)
    g=ground('#7fd957');
    for i in range(70):ball((R.uniform(-9,9),R.uniform(-6.4,6.4),-.02),(R.uniform(.5,1.5),R.uniform(.4,1.1),.03),R.choice(['#8be262','#76d04f','#84dd5c']),rough=.95,sss=0,coat=0)
    for i in range(46):
        t=i/46*2*math.pi;x=8.3*max(-1,min(1,1.35*math.cos(t)));y=5.75*max(-1,min(1,1.35*math.sin(t)));k=R.random()
        if k<.72:
            for _ in range(3):ball((x+R.uniform(-.4,.4),y+R.uniform(-.35,.35),.2),R.uniform(.38,.62),R.choice(['#3aa845','#46b94c','#2f9a45']),rough=.8)
        else:ball((x,y,.1),(.5,.42,.36),'#b9c2cf',rough=.8)
        if R.random()<.8:
            fx,fy=x*.95+R.uniform(-.3,.3),y*.93+R.uniform(-.3,.3);c=R.choice(['#ff6fa8','#ffffff','#ffb21f','#b07bff'])
            for j in range(5):ball((fx+.13*math.cos(j*1.257),fy+.13*math.sin(j*1.257),.75),(.1,.1,.05),c)
            ball((fx,fy,.79),.08,'#ffd21f')
    cam((0,0,20),(0,0.001,0),lens=39);out('field',1600,1100)
def S_room():
    for nm,ni in(('room',0),('room_night',1)):
        reset('#2a2f7a' if ni else '#fff4e2',.8 if ni else .75)
        room('#5b57a8' if ni else '#ffd88f','#7a5a86' if ni else '#d9955a','#8f7fe0' if ni else '#ff8fb0','#524e9c' if ni else '#ffe2a8',True,ni)
        shelf(5.4,5.6,['#ff5d6c','#35b6ff','#ffd21f','#7be05a']);box((6.4,3.9,1.3),(2.6,1.4,2.6),'#4fc3c0',.12)
        for z in(.75,1.85):box((6.4,3.15,z),(2.2,.12,.9),'#7fe0da',.06);ball((6.4,3.02,z),.1,'#ffffff')
        cyl((6.9,3.8,3.0),.1,.8,'#ffffff');cyl((6.9,3.8,3.55),.62,.7,'#ffe27a',r2=.4,emit=2.2 if ni else .25)
        cyl((-7.6,3.6,.5),.55,1,'#ff9f43',r2=.7)
        for a in range(7):ball((-7.6+.55*math.cos(a),3.5+.3*math.sin(a),1.6+.25*(a%3)),(.3,.2,.6),'#46b94c',rot=(0,(a-3)*14,0))
        if ni:area((-3,-4,7),(0,1,1),5,420,'#8f9bff');area((6.8,2.6,3.6),(3,0,1),1,60,'#ffd98a')
        else:sun((42,-16,-30),2.3,16);area((3,-6,7),(0,2,2),5,250)
        cam((0,-11.5,3.7),(0,3,3.0),lens=34);out(nm,1600,1100)
def S_play():
    for nm,w,st,fl,rg in(('play_blue','#5fb4ff','#6fbdff','#f0b878','#ffd35c'),('play_pink','#ff94bd','#ff9fc5','#f3c08a','#8fd8ff'),('play_teal','#3fc9bd','#4fd2c6','#eeb676','#ff9f6b'),('play_violet','#a98bff','#b498ff','#efb87c','#ffd35c')):
        reset('#ffffff',.7);room(w,fl,rg,st,False);sun((42,-16,-30),2.2,16);area((3,-6,7),(0,2,2),5,250)
        for i in range(-7,8):
            c=['#ff5d6c','#ffd21f','#35b6ff','#7be05a','#ff9f43'][i%5];cyl((i*1.35,4.6,8.1-.22*abs(i%3)),.5,.1,c,rot=(90,180,0),r2=.5,v=3,bev=.03)
        shelf(-6.6,4.6,['#ff5d6c','#ffd21f','#35b6ff','#7be05a']);shelf(6.8,4.9,['#ffd21f','#7be05a','#ff5d6c','#b07bff'])
        for x,y,c,z in((-7.4,1.6,'#ff5d6c',.55),(-6.2,1.2,'#35b6ff',.55),(-6.8,1.5,'#ffd21f',1.65)):box((x,y,z),(1.05,1.05,1.05),c,.12,rot=(0,0,R.uniform(-14,14)))
        ball((7.3,1.3,.85),.85,'#ff5d6c');tor((7.3,1.3,.85),.8,.09,'#ffffff',rot=(70,20,0));cyl((5.6,.6,.2),.55,.3,'#35b6ff');cyl((5.6,.6,.5),.42,.3,'#ffd21f');cyl((5.6,.6,.8),.3,.3,'#7be05a')
        cam((0,-11.5,3.9),(0,3,3.3),lens=34);out(nm,1500,1030)
def S_kitchen():
    reset('#fff4e2',.7);sun((44,-18,-30),2.2,16);area((3,-6,8),(0,1,2),5,260)
    box((0,5,4),(26,.4,14),'#ffe9c4',0,sss=0,coat=0)
    for i in range(-11,12):
        for j in range(5):box((i*1.12,4.75,2.2+j*1.12),(1.04,.12,1.04),'#8fe0d6' if(i+j)%2 else '#ffffff',.05,rough=.15,coat=.6)
    box((0,2.2,-.4),(26,5.6,.8),'#e8a765',.1,rough=.3);box((0,2,-3),(26,5,5),'#ff8a6b',.1)
    box((0,4.3,7.7),(26,1,.2),'#d99657',.05)
    for i,c in enumerate(['#ff5d6c','#ffd21f','#35b6ff','#7be05a','#ff9f43','#b07bff','#ff8fb0','#4fc3c0']):cyl((-7+i*2,4.2,8.25),.42,.9,c,bev=.1);cyl((-7+i*2,4.2,8.75),.36,.16,'#ffffff')
    cyl((-7.4,3.2,.7),.85,1.3,'#ff5d6c',bev=.15);tor((-7.4,3.2,1.35),.85,.09,'#ffffff');cyl((-7.4,3.2,1.5),.8,.16,'#ff8a93');ball((-7.4,3.2,1.68),.15,'#ffffff')
    cyl((7.4,3,.75),.5,1.4,'#4fc3c0',r2=.6)
    for a in range(4):tube([(7.4+.1*a-.15,3,1.2),(7.3+.35*(a-1.5),2.9,2.6)],.06,'#d99657');ball((7.3+.35*(a-1.5),2.9,2.75),(.2,.08,.3),'#d99657')
    cam((0,-10,6.2),(0,2.6,1.9),lens=33);out('kitchen',1600,1100)
def S_salon():
    reset('#ffeefc',.75);sun((44,-18,-30),2.0,16);area((0,-7,7),(0,3,4),6,260)
    room('#ff9fd0','#f7d9ff',None,'#ffaed8',False)
    box((0,4.7,5.4),(8.6,.3,7.4),'#ffffff',.5);box((0,4.52,5.4),(7.6,.12,6.4),'#bfe9ff',.4,rough=.7,coat=0,emit=.12)
    for i in range(7):
        for s in(-1,1):ball((s*4.05,4.4,2.6+i*.95),.2,'#fff3b0',emit=1.6)
    box((-7,3.9,1.4),(3,1.5,.25),'#ffffff',.08);box((7,3.9,1.4),(3,1.5,.25),'#ffffff',.08)
    for i,c in enumerate(['#ff5d9a','#35b6ff','#ffd21f']):
        for s in(-7.8,6.2):cyl((s+i*.8,3.8,2.1),.27,1,c,bev=.08);cyl((s+i*.8,3.8,2.75),.13,.35,'#ffffff')
    cam((0,-11.5,4.2),(0,3,4.0),lens=34);out('salon',1600,1100)
def S_sea():
    reset();sky('#0a5fc4','#1fb0e8');sun((25,-10,-10),3.2,20,'#fff3d6');area((0,2,14),(0,6,0),8,700,'#d5f4ff')
    g=ground('#ffd27a')
    for i in range(18):ball((R.uniform(-12,12),R.uniform(2,16),-.1),(R.uniform(1,2.4),R.uniform(.8,1.6),.32),'#ffe6ab',rough=.95)
    for x in(-9.4,-8,-6.4,6.8,8.4,9.9,-11,11.4):
        y=R.uniform(5,9);h=R.uniform(3,6.5);c=R.choice(['#2fb36a','#1f9a72','#58c94f'])
        tube([(x,y,0),(x+.45,y,h*.3),(x-.4,y,h*.62),(x+.3,y,h)],[.24,.24,.18,.05],c)
    for x,y,c in((-6.9,4.4,'#ff5d8f'),(7.6,4.2,'#ff8a3d'),(-4.6,8.6,'#b07bff'),(5,9,'#ff5d8f')):
        for a in range(7):t=(a-3)*.33;tube([(x,y,0),(x+math.sin(t)*.7,y+R.uniform(-.3,.3),.8),(x+math.sin(t)*1.3,y,1.1+R.uniform(.2,1))],[.2,.17,.13],c)
    for i in range(6):ball((R.choice([-1,1])*R.uniform(3,9),R.uniform(3,6),.2),(R.uniform(.4,.9),.5,.4),'#8f9fc4',rough=.8)
    for i in range(26):ball((R.uniform(-10,10),R.uniform(5,12),R.uniform(1,10)),R.uniform(.07,.22),'#d6f7ff',rough=.05,coat=1,emit=.25)
    cam((0,-8,4.6),(0,8,4.4),lens=32);out('sea',1600,1100)
def S_hospital():
    reset('#ffffff',.8);sun((42,-16,-30),2.0,16);area((3,-6,7),(0,2,2),5,240);room('#a5e6f5','#dff6f3',None,'#b3ebf8',True)
    box((0,2.2,1.0),(7.6,2.6,.9),'#ffffff',.3);box((0,2.2,.35),(7.2,2.3,.7),'#4fc3c0',.1);box((5.7,4.6,5.6),(1.9,.25,1.9),'#ffffff',.25);box((5.7,4.42,5.6),(1.2,.1,.38),'#ff4d5e',.06);box((5.7,4.42,5.6),(.38,.1,1.2),'#ff4d5e',.06)
    box((6.9,3.4,1.2),(2.2,1.6,2.4),'#ffffff',.15)
    for i,c in enumerate(['#ff5d6c','#35b6ff','#7be05a']):cyl((6.2+i*.7,3.3,2.75),.24,.7,c);cyl((6.2+i*.7,3.3,3.18),.2,.16,'#ffffff')
    cam((0,-11.5,3.9),(0,3,3.0),lens=34);out('hospital',1600,1100)
def S_night():
    reset();sky('#0d1550','#3f4bb0');bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=1.1;sun((50,20,30),2.4,10,'#b9c6ff');ground('#3f9486')
    for x,y,s,c in((-13,26,8,'#2f7a78'),(-2,30,9,'#3a8786'),(11,25,8,'#2c7470'),(22,30,9,'#3a8786'),(-24,30,9,'#3a8786')):ball((x,y,-3),(s*1.3,s*.8,s*.82),c,rough=.9,sss=0)
    for a in((-10,13,1.5),(9.6,12,1.4),(12.5,15,1.6)):tree(*a[:2],0,a[2],'#24696a',None)
    for a in((-6,19,1.5),(5.4,20,1.5)):pine(*a[:2],0,a[2],'#1f5f66')
    ball((8.6,40,18),2.6,'#fff2b5',emit=1.6)
    for i in range(70):ball((R.uniform(-26,26),42,R.uniform(9,26)),R.uniform(.06,.17),'#ffffff',seg=12,emit=3)
    cam((0,-7,3.6),(0,12,4.2),lens=34);out('night',1600,1100)
def S_hills():
    reset();sun((52,-14,-35),3.0,8)
    for i in range(-2,7):
        for k,(x,s,c) in enumerate(((0,3.0,'#8ddc76'),(3.4,2.3,'#a4e892'),(6.2,2.7,'#7fd368'))):ball((x+i*8,6+k,-1.4),(s*1.25,1.6,s*(1+.12*(k%2))),c,rough=.9,sss=0)
        tree(.8+i*8,4.3,.6,.62);pine(4.0+i*8,4,.3,.7);pine(4.8+i*8,4.4,.2,.55);tree(6.9+i*8,4.2,.6,.5,'#5cc648',None);bush(2.4+i*8,3.8,.2,.8)
    cam((12,-20,1.7),(12,0,1.7),ortho=16);out('hills',1600,480,True,48)
def S_space():
    reset();sky('#140a3c','#4a2a9a');bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=1.0;sun((50,-30,-30),3.2,8)
    for i in range(120):ball((R.uniform(-26,26),42,R.uniform(-14,24)),R.uniform(.05,.16),R.choice(['#ffffff','#ffe9a8','#bfe3ff']),seg=10,emit=3)
    ball((-9,26,10),3.2,'#ff8f5a',rough=.8);tor((-9,26,10),4.7,.42,'#ffd98a',rot=(68,18,0),rough=.8)
    ball((10.5,28,12),2.2,'#35c9d9',rough=.8);ball((9.6,26.1,12.7),(.9,.3,.6),'#7fe8ee',rough=.8)
    ball((12,30,1.5),1.2,'#ff7ac0',rough=.8);ball((-13,30,1),1.5,'#8bd92f',rough=.8)
    ball((0,14,-11.4),(26,12,10.6),'#8f7fd6',rough=.95)
    for i in range(16):
        x=R.uniform(-11,11);y=R.uniform(3.5,9);tor((x,y,-.74-(x*x)*.008),R.uniform(.4,1.1),.16,'#a596e6',rough=.95)
    cam((0,-8,3.4),(0,10,4.6),lens=32);out('space',1600,1100)
def S_beach():
    reset();sky('#36a8ff','#d9f6ff');sun((50,-16,-35),3.2,8);ground('#ffe0a0');box((0,24,.0),(80,22,.3),'#27b7e6',.1,rough=.12,coat=1)
    for i in range(5):ball((R.uniform(-16,16),13.1,.0),(R.uniform(3,6),.5,.2),'#ffffff',rough=.9)
    ball((-8,34,-1),(7,3,3.6),'#74d455',rough=.9);ball((13,36,-1),(9,3,4.4),'#8fdf78',rough=.9);cloud(-8,40,14,2.2);cloud(6,42,16,2.6);cloud(16,40,12,1.8)
    for x,y,s in((-8.2,6.5,1),(8.8,7,1.15)):
        d=1 if x<0 else -1;tube([(x,y,0),(x+.3*d,y,2.2*s),(x+1.0*d,y,4.6*s)],[.36,.28,.22],'#b8773f')
        for a in range(8):
            t=a*.785;tube([(x+d,y,4.6*s),(x+d+1.2*math.cos(t),y+.8*math.sin(t),5.2*s),(x+d+2.3*math.cos(t),y+1.5*math.sin(t),4.2*s)],[.26,.34,.05],['#3fbf4f','#2fa547'][a%2])
        for q in(-.25,.25):ball((x+d+q,y-.3,4.4*s),.26,'#8a5a34')
    cyl((6.1,4.4,.4),.55,.8,'#ff5d6c',r2=.7);tor((6.1,4.4,.85),.62,.07,'#ffffff');ball((-5.8,3.6,.5),.62,'#ff5d6c')
    for a in range(3):tor((-5.8,3.6,.5),.6,.09,'#ffffff',rot=(90,0,a*60))
    for i in range(9):ball((R.uniform(-9,9),R.uniform(1,5),.03),(.2,.16,.09),R.choice(['#ff9fc5','#ffffff','#ffb26b']))
    cam((0,-7,3.6),(0,12,3.4),lens=34);out('beach',1600,1100)
def S_candy():
    reset();sky('#ff9fd6','#fff0fa');sun((52,-14,-35),3.0,8);ground('#ffd3ea')
    for x,y,s,c in((-13,26,8,'#b9f0dd'),(-2,30,9,'#ffe6a8'),(11,25,8,'#c9b8ff'),(21,30,9,'#ffb3d2'),(-23,30,9,'#ffb3d2')):ball((x,y,-3),(s*1.3,s*.8,s*.82),c,rough=.7)
    def lolly(x,y,s,c):
        cyl((x,y,1.7*s),.09*s,3.4*s,'#ffffff');cyl((x,y,3.7*s),1.05*s,.4*s,c,rot=(90,0,0),bev=.12*s,rough=.15,coat=1)
        tube([(x+.86*s*(1-i/26)*math.cos(i*.6),y-.24*s,3.7*s+.86*s*(1-i/26)*math.sin(i*.6)) for i in range(25)],.075*s,'#ffffff')
    for a in((-8.4,9,1.25,'#ff4d8d'),(8.6,9.5,1.3,'#35b6ff'),(-5.6,15,1.2,'#9a5cff'),(5.6,16,1.3,'#3fcf5f'),(11.5,14,1.4,'#ff8f2e'),(-11.8,14,1.5,'#ffc91f')):lolly(*a)
    for i in range(24):ball((R.uniform(-10,10),R.uniform(2,11),.18),R.uniform(.16,.36),R.choice(['#ff4d8d','#ffc91f','#35b6ff','#3fcf5f','#9a5cff','#ffffff']),rough=.12,coat=1)
    cloud(-9,38,14,2,'#fff3fb');cloud(4,36,15,2.4,'#fff3fb');cloud(15,34,11.5,1.8,'#fff3fb')
    cam((0,-7,3.6),(0,12,3.2),lens=34);out('candy',1600,1100)
def S_shop():
    reset('#fff4e2',.72);sun((44,-18,-30),2.2,16);area((3,-6,8),(0,1,2),5,260);room('#ffcf8a','#e8b27a',None,'#ffd99c',False)
    for z in(3.3,5.4):
        box((0,4.4,z),(19,1.0,.2),'#c98244',.06)
        for i in range(15):
            x=-8.6+i*1.23;c=R.choice(['#ff5d6c','#ffd21f','#35b6ff','#7be05a','#ff9f43','#b07bff','#ff8fb0'])
            if i%3==0:cyl((x,4.3,z+.6),.38,.95,c,bev=.1);cyl((x,4.3,z+1.13),.3,.14,'#ffffff')
            elif i%3==1:box((x,4.3,z+.55),(.8,.6,.9),c,.08);box((x,3.98,z+.55),(.5,.06,.4),'#ffffff',.03)
            else:ball((x,4.2,z+.42),.36,c,rough=.2)
    for i in range(16):cyl((-9+i*1.2,3.4,7.4),.6,1.3,['#ff5d6c','#ffffff'][i%2],rot=(62,0,0),bev=.05)
    box((0,1.4,.5),(26,3.4,1.4),'#d98f50',.15,rough=.35);box((0,-.35,-.1),(26,.2,2.2),'#ff8a6b',.05)
    cam((0,-11,5.0),(0,2.8,2.7),lens=34);out('shop',1600,1100)
def S_forest():
    reset();sky('#6fd0ff','#e8fbe0');sun((50,-18,-35),3.0,8);ground('#5fc84a')
    for i in range(9):pine(-14+i*3.6,20+(i%3)*2,0,2.3+.4*(i%2),['#2f9a55','#268a4d','#3aa860'][i%3])
    for a in((-8.8,9,1.7),(9.2,9.5,1.7)):tree(*a[:2],0,a[2])
    for a in((-6.4,12,1.6),(6.6,13,1.6)):pine(*a[:2],0,a[2])
    for x,y,s in((-6,4.6,1.1),(6.8,4.2,1.3),(-9.4,4,1.2),(9.6,5,1)):cyl((x,y,.35*s),.2*s,.8*s,'#fff1dc',r2=.15*s);ball((x,y,.82*s),(.55*s,.55*s,.36*s),'#ff4a4a',rough=.3);ball((x-.18*s,y-.42*s,1.0*s),.09*s,'#ffffff');ball((x+.2*s,y-.46*s,.9*s),.08*s,'#ffffff')
    for i in range(20):flower(R.uniform(-10,10),R.uniform(2,9),0,R.uniform(.7,1.1),R.choice(['#ffffff','#ffd21f','#b07bff']))
    for a in((-7.6,7,1.3),(7.8,7,1.2)):bush(*a[:2],0,a[2])
    cam((0,-7,3.6),(0,12,3.4),lens=34);out('forest',1600,1100)
S=[k[2:] for k in list(globals()) if k.startswith('S_')]
if __name__=='__main__':
    for n in sys.argv[1:] or S:globals()['S_'+n]()
