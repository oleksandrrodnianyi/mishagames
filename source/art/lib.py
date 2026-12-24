import bpy,math,random,os
from mathutils import Vector
C=bpy.context;D=bpy.data
def hx(h):
    h=h.lstrip('#');f=lambda c:(c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def reset(bg='#cfeaff',strength=.55):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.cycles.max_bounces=5
    s.view_settings.view_transform='Standard';s.view_settings.look='None'
    w=D.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes.get('Background')
    n.inputs[0].default_value=hx(bg);n.inputs[1].default_value=strength
    _m.clear()
def sun(rot=(40,-25,20),e=3.0,ang=12,col='#fff1d6'):
    l=D.lights.new('s','SUN');l.energy=e;l.angle=math.radians(ang);l.color=hx(col)[:3];o=D.objects.new('s',l);o.rotation_euler=[math.radians(a) for a in rot];bpy.context.collection.objects.link(o);return o
def area(loc,to,size=4,e=200,col='#ffffff'):
    l=D.lights.new('a','AREA');l.energy=e;l.size=size;l.color=hx(col)[:3];o=D.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);return o
_m={}
def mat(c,rough=.42,sss=.12,emit=0,metal=0,alpha=1,coat=.15):
    k=(c,rough,sss,emit,metal,alpha,coat)
    if k in _m:return _m[k]
    m=D.materials.new(c);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=hx(c);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.3,.15,.1)
    I['Coat Weight'].default_value=coat;I['Alpha'].default_value=alpha
    if emit:I['Emission Color'].default_value=hx(c);I['Emission Strength'].default_value=emit
    _m[k]=m;return m
def fin(o,c,**k):
    o.data.materials.clear();o.data.materials.append(mat(c,**k) if isinstance(c,str) else c)
    for p in o.data.polygons:p.use_smooth=True
    return o
def ball(loc,r,c,rot=(0,0,0),seg=48,**k):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc,rotation=[math.radians(a) for a in rot]);o=bpy.context.object;o.scale=r if isinstance(r,(tuple,list)) else(r,r,r);return fin(o,c,**k)
def box(loc,s,c,bev=.1,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=[math.radians(a) for a in rot]);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=5
    return fin(o,c,**k)
def cyl(loc,r,h,c,rot=(0,0,0),bev=.05,r2=None,v=48,**k):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=[math.radians(a) for a in rot]);o=bpy.context.object
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE'
    return fin(o,c,**k)
def tor(loc,R,r,c,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=[math.radians(a) for a in rot],major_segments=64,minor_segments=20);return fin(bpy.context.object,c,**k)
def tube(pts,rad,c,**k):
    cu=D.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=8;cu.use_fill_caps=True;cu.resolution_u=16
    s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for i,(p,b) in enumerate(zip(pts,s.bezier_points)):
        b.co=p;b.handle_left_type=b.handle_right_type='AUTO';b.radius=rad[i] if isinstance(rad,(list,tuple)) else rad
    o=D.objects.new('t',cu);bpy.context.collection.objects.link(o);cu.materials.append(mat(c,**k) if isinstance(c,str) else c)
    for p,r in((pts[0],rad[0] if isinstance(rad,(list,tuple)) else rad),(pts[-1],rad[-1] if isinstance(rad,(list,tuple)) else rad)):
        if r>.02:ball(p,r,c,**k)
    return o
def meta(balls,c,res=.05,**k):
    m=D.metaballs.new('m');m.resolution=res;m.render_resolution=res;m.threshold=.6;o=D.objects.new('m',m);bpy.context.collection.objects.link(o)
    for(p,r) in balls:
        e=m.elements.new();e.co=p
        if isinstance(r,(tuple,list)):e.type='ELLIPSOID';e.radius=1.35;e.size_x,e.size_y,e.size_z=r
        else:e.radius=r*1.35
    m.materials.append(mat(c,**k));return o
def text(t,loc,size,c,rot=(90,0,0),ex=.08,**k):
    cu=D.curves.new('x','FONT');cu.body=t;cu.size=size;cu.extrude=ex;cu.bevel_depth=.025;cu.align_x='CENTER';cu.align_y='CENTER'
    cu.font=D.fonts.load(os.path.expanduser('~/art/font.ttf'));o=D.objects.new('x',cu);o.location=loc;o.rotation_euler=[math.radians(a) for a in rot];bpy.context.collection.objects.link(o);cu.materials.append(mat(c,**k));return o
def cam(loc,to,ortho=None,lens=50,shift=(0,0)):
    c=D.cameras.new('c');o=D.objects.new('c',c);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    else:c.lens=lens
    c.shift_x,c.shift_y=shift;bpy.context.scene.camera=o;return o
def render(name,w,h,alpha=True,sp=48):
    s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=alpha;s.cycles.samples=sp
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';s.render.image_settings.compression=10
    s.render.filepath=os.path.expanduser('~/art/out/'+name+'.png');bpy.ops.render.render(write_still=True)
