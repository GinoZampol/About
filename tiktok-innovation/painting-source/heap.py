import bpy,math,random,sys
from mathutils import Vector
PCT,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;pi=math.pi
def mat(n,col,rough=.6,metal=0,var=.35,scale=3,bump=.25,col2=None,trans=0,emit=0,wood=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');N=t.nodes.new
    tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');t.links.new(tc.outputs['Object'],mp.inputs[0])
    if wood:mp.inputs['Scale'].default_value=(1,1,9)
    ns=N('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=9;t.links.new(mp.outputs[0],ns.inputs['Vector'])
    r=N('ShaderNodeValToRGB');c2=col2 or tuple(c*var for c in col);r.color_ramp.elements[0].color=(*c2,1);r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].color=(*col,1);r.color_ramp.elements[1].position=.62
    t.links.new(ns.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Transmission Weight'].default_value=trans
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.06;t.links.new(ns.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emit
    return m
brass=mat('brass',(.75,.46,.16),.32,1,.3);iron=mat('iron',(.10,.095,.09),.42,.7,.4,6);oak=mat('oak',(.33,.17,.075),.6,wood=True,var=.3,scale=4);marble=mat('marble',(.72,.66,.55),.55,var=.45,scale=2.2,bump=.5)
stone=mat('stone',(.36,.30,.23),.9,var=.3,scale=2.5,bump=.9);red=mat('red',(.38,.055,.03),.6,var=.4);green=mat('green',(.05,.13,.09),.6);blue=mat('blue',(.05,.10,.17),.6);page=mat('page',(.75,.62,.40),.85,var=.55,scale=9)
cream=mat('cream',(.66,.57,.41),.5,var=.6);black=mat('black',(.022,.02,.02),.2,var=.6);screen=mat('screen',(.05,.075,.075),.12,var=.6,bump=.02);clay=mat('clay',(.50,.21,.09),.75);glass=mat('glass',(1,.60,.24),.12,trans=.35,var=.8,bump=0,emit=.85,scale=1);fil=mat('fil',(1,.55,.18),emit=26);fire=mat('fire',(1,.33,.05),emit=2.6,var=.5,col2=(1,.12,.01));white=mat('white',(.8,.76,.66),.5,var=.8)
def fin(o,m,bev=0,sm=True):
    o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    if sm:
        for p in o.data.polygons:p.use_smooth=True
        e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=math.radians(38)
    return o
def mesh(v,f,m,bev=0,sm=True):
    d=bpy.data.meshes.new('m');d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new('o',d);sc.collection.objects.link(o);return fin(o,m,bev,sm)
def box(x,y,z,sx,sy,sz,m,bev=.04):
    X,Y,Z=sx/2,sy/2,sz/2;v=[(x+a*X,y+b*Y,z+c*Z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    return mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,bev)
def lathe(pr,m,n=64,flute=0,close=True):
    v=[];f=[]
    for r,z in pr:
        for i in range(n):
            q=r*(1-flute*abs(math.sin(i/n*pi*20)));a=2*pi*i/n;v.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(len(pr)-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    if close:f+= [tuple(range(n))[::-1],tuple(range((len(pr)-1)*n,len(pr)*n))]
    return mesh(v,f,m)
def cyl(r,h,m,x=0,y=0,z=0,ax='z',bev=.02,n=48):
    o=lathe([(r,-h/2),(r,h/2)],m,n);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
    o.location=(x,y,z);o.rotation_euler=(pi/2,0,0) if ax=='y' else (0,pi/2,0) if ax=='x' else (0,0,0);return o
def tor(R,r,m,x=0,y=0,z=0,ax='y'):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=80,minor_segments=16);o=bpy.context.object;fin(o,m);o.location=(x,y,z);o.rotation_euler=(pi/2,0,0) if ax=='y' else (0,pi/2,0) if ax=='x' else (0,0,0);return o
def sph(r,m,x=0,y=0,z=0,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=48,ring_count=24);o=bpy.context.object;fin(o,m);o.location=(x,y,z);o.scale=s;return o
def gear(R,h,n,m,x=0,y=0,z=0):
    pts=[]
    for i in range(n):
        for da,r in((-.3,R*.86),(-.2,R),(.2,R),(.3,R*.86)):
            a=2*pi*(i+da)/n;pts.append((r*math.cos(a),r*math.sin(a)))
    k=len(pts);hub=[(R*.62*math.cos(math.atan2(b,a)),R*.62*math.sin(math.atan2(b,a))) for a,b in pts];v=[(a,s*h/2,b) for s in(-1,1) for a,b in pts]+[(a,s*h/2,b) for s in(-1,1) for a,b in hub]
    f=[]
    for i in range(k):
        j=(i+1)%k;f+=[(i,j,k+j,k+i),(2*k+i,3*k+i,3*k+j,2*k+j),(i,2*k+i,2*k+j,j),(k+i,k+j,3*k+j,3*k+i)]
    o=mesh(v,f,m,.02);parts=[o]+[box(0,0,0,R*1.3,h*.7,R*.14,m) for _ in range(3)]
    for i,p in enumerate(parts[1:]):p.rotation_euler=(0,i*pi/3,0)
    return grp(parts+[cyl(R*.2,h*1.4,m,ax='y')],x,y,z)
def tube(pts,r,m):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);c.materials.append(m);return o
def grp(os,x,y,z,rx=0,ry=0,rz=0,s=1):
    os=os if isinstance(os,list) else [os]
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e)
    for o in os:
        if o.parent is None:o.parent=e
    e.location=(x,y,z);e.rotation_euler=[math.radians(a) for a in(rx,ry,rz)];e.scale=(s,s,s);return e
# ---- inventions (front = -y). px->world: x=(px-600)/100, z=(1920-py)/100
def computer():
    r=[box(0,0,1.0,2.3,1.7,1.75,cream,.12),box(0,-.86,1.08,1.85,.1,1.3,cream,.06),box(0,-.9,1.1,1.55,.08,1.05,screen,.12),box(0,-.1,.06,2.6,2.2,.2,cream,.06),box(.85,-.93,.3,.16,.05,.08,brass,.01)]
    return r
def keyboard():return [box(0,0,0,2.2,.8,.14,cream,.04)]+[box(-.95+i*.158,-.26+j*.17,.1,.12,.12,.08,page if (i+j)%5 else black,.02) for i in range(13) for j in range(4)]
def tv():return [box(0,0,.95,2.5,1.5,1.8,oak,.1),box(-.3,-.77,.98,1.65,.08,1.35,cream,.12),box(-.3,-.82,.98,1.45,.08,1.15,screen,.2),cyl(.16,.14,brass,.88,-.8,1.4,'y'),cyl(.16,.14,brass,.88,-.8,1.0,'y')]+[box(.88,-.78,.35+i*.1,.42,.04,.04,black,.01) for i in range(4)]+[tube([(-.1,0,1.85),(-.9,0,3.0)],.025,brass),tube([(.1,0,1.85),(.75,0,3.1)],.025,brass)]
def phone():return [lathe([(.95,0),(.92,.2),(.6,.62),(.42,.85),(.0,.9)],black,4*12),cyl(.42,.1,brass,0,-.66,.42,'y'),tube([(-.95,0,1.15),(-.6,0,1.36),(0,0,1.4),(.6,0,1.36),(.95,0,1.15)],.12,black),sph(.26,black,-.98,0,1.05,(1,1,.7)),sph(.26,black,.98,0,1.05,(1,1,.7))]
def bulb():
    pr=[(.32,0),(.34,.3),(.42,.6),(.72,1.0),(.92,1.45),(.88,1.9),(.6,2.25),(.25,2.4),(.01,2.43)];g=lathe(pr,glass,close=False);s=g.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2
    return [g,lathe([(.34,-.62),(.37,-.55),(.33,-.48),(.37,-.41),(.33,-.34),(.37,-.27),(.33,-.2),(.37,-.13),(.33,-.05),(.36,.05)],brass),cyl(.16,.2,black,z=-.68),tube([(-.1,0,0),(-.2,0,1.1),(-.1,0,1.45),(0,0,1.2),(.1,0,1.45),(.2,0,1.1),(.1,0,0)],.016,fil)]
def gramo():
    pr=[(.07,0),(.1,.5),(.17,1.0),(.32,1.5),(.62,1.95),(1.05,2.25),(1.4,2.35)];n=48;v=[];f=[]
    for j,(r,z) in enumerate(pr):
        for i in range(n):
            a=2*pi*i/n;q=r*(1+.07*(j/6)**2*abs(math.cos(a*5)));v.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(6):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    h=mesh(v,f,brass);so=h.modifiers.new('s','SOLIDIFY');so.thickness=.03;su=h.modifiers.new('u','SUBSURF');su.levels=su.render_levels=2
    h.location=(-.2,.25,1.2);h.rotation_euler=(math.radians(58),math.radians(-22),0)
    return [box(0,0,.4,1.9,1.6,.8,oak,.08),box(0,0,.04,2.1,1.8,.12,oak,.04),cyl(.7,.06,black,0,0,.84),h,tube([(-.2,.25,1.2),(-.1,.6,1.0),(.4,.5,.95)],.06,brass)]
def loco():
    r=[cyl(.85,3.6,iron,0,.6,1.55,'y',.04),cyl(.88,.14,brass,0,-1.05,1.55,'y'),cyl(.72,.1,iron,0,-1.2,1.55,'y',.05),cyl(.1,.14,brass,0,-1.3,1.55,'y'),lathe([(.2,0),(.2,.7),(.24,.75),(.42,1.15),(.44,1.25),(.34,1.27)],iron),cyl(.3,.4,brass,0,.2,2.45),sph(.3,brass,0,.2,2.65),box(0,-1.1,.62,2.3,.25,.4,red,.04),cyl(.24,.3,brass,0,-1.3,2.42,'y',.05),cyl(.19,.05,white,0,-1.47,2.42,'y')]
    r[4].location=(0,-.7,2.3)
    r+=[cyl(.2,.12,iron,s*.75,-1.28,.62,'y') for s in(-1,1)]+[box(s*(.12+i*.2),-1.35,.2,.07,.5,.62,iron,.02) for s in(-1,1) for i in range(5)]
    for s in(-1,1):
        for yy in(-.2,1.2,2.4):r+=[tor(.55,.07,iron,s*.95,yy,.5,'x'),cyl(.14,.16,red,s*.95,yy,.5,'x')]
    return r+[box(0,2.6,1.9,2.2,1.5,2.2,iron,.05),box(0,2.6,3.05,2.5,1.8,.12,iron,.05)]
def book(l,d,h,c):return [box(0,0,h-.05,l,d,.1,c,.03),box(0,0,.05,l,d,.1,c,.03),box(-l/2+.05,0,h/2,.12,d,h,c,.05),box(.04,0,h/2,l-.14,d-.12,h-.18,page,.01)]+[box(-l/2-.01,0+k*d*.3,h/2,.05,.07,h+.03,brass,.01) for k in(-1,1)]
def clock():
    r=[cyl(1.15,.3,oak,ax='y',bev=.06),tor(1.13,.11,brass,0,-.14),cyl(1.03,.06,white,0,-.16,0,'y')]
    for i in range(12):
        a=i*pi/6;b=box(0,0,0,.07,.04,.24,black,.005);b.location=(.82*math.sin(a),-.21,.82*math.cos(a));b.rotation_euler=(0,a,0);r.append(b)
    for a,l,w in((.52,.72,.05),(-.95,.5,.08)):
        b=box(0,0,l/2-.08,w,.03,l,black,.01);b.location=(0,-.24,0);b.rotation_euler=(0,a,0);r.append(b)
    return r
def wheel(R=1.7):return [tor(R,.15,oak),tor(R+.1,.07,iron),cyl(.3,.6,oak,ax='y',bev=.06),cyl(.16,.7,iron,ax='y')]+[(lambda b,a:(setattr(b,'rotation_euler',(0,a,0)),b)[1])(box(0,0,R/2+.05,.15,.13,R-.2,oak,.03),i*pi/5) for i in range(10)]
def column(h=3.4):return [lathe([(.72,0),(.7,h*.5),(.62,h)],marble,120,.07),lathe([(.62,h),(.7,h+.06),(.66,h+.12),(.95,h+.42),(.95,h+.46)],marble),box(0,0,h+.6,2.1,2.1,.28,marble,.05)]
def amphora():return [lathe([(.28,0),(.3,.1),(.2,.2),(.6,.75),(.82,1.4),(.75,1.9),(.36,2.3),(.28,2.7),(.4,2.85),(.36,2.88)],clay),tor(.825,.03,black,0,0,1.42,'z'),tor(.7,.03,black,0,0,1.0,'z')]+[tube([(s*.3,0,2.65),(s*.85,0,2.6),(s*.72,0,1.95)],.07,clay) for s in(-1,1)]
def tablet():
    r=[box(0,0,1.1,1.7,.3,2.2,stone,.18)]
    for j in range(8):
        x=-.62
        while x<.6:
            w=random.uniform(.06,.2);r.append(box(x+w/2,-.16,2-j*.24,w,.03,.09,black,.005));x+=w+.08
    return r
def press():
    return [box(s*1.0,0,1.5,.32,.5,3,oak,.05) for s in(-1,1)]+[box(0,0,2.9,2.5,.6,.4,oak,.06),box(0,0,.75,2.2,1.9,.25,oak,.05),box(0,0,1.0,1.4,1.3,.12,page,.02),box(0,0,1.65,1.5,1.2,.24,oak,.04),box(0,0,.2,2.6,.8,.4,oak,.06),tube([(0,-.1,2.25),(1.4,-.9,2.3)],.06,iron)]+[tor(.17,.05,iron,0,0,1.85+i*.11,'z') for i in range(8)]+[cyl(.15,1.2,iron,0,0,2.2)]
def globe():
    a=tor(1.0,.05,brass);return [sph(.85,blue),a,tor(1.0,.04,brass,ax='z'),cyl(.05,2.2,brass),lathe([(.6,-1.6),(.55,-1.45),(.12,-1.3),(.1,-1.0)],oak)]
def flame(x,y,r,h,t):
    v=lathe([(.02,0),(r*.8,h*.1),(r,h*.24),(r*.72,h*.48),(r*.38,h*.7),(r*.13,h*.88),(.005,h)],fire,24)
    for p in v.data.vertices:p.co.x+=.16*math.sin(p.co.z*4.2+x*9)*(p.co.z/h);p.co.y*=.6
    v.location=(x,y,1.2);v.rotation_euler=(0,math.radians(t),0);return v
def brazier():return [lathe([(.5,0),(.15,.2),(.12,.7),(.5,.95),(.85,1.25),(.9,1.35),(.8,1.35),(.4,1.1)],brass)]+[flame(*a) for a in((0,0,.42,1.7,5),(-.4,-.1,.27,1.15,-12),(.42,0,.28,1.25,14),(.15,-.3,.24,.95,8),(-.15,.2,.26,1.45,-6))]
def smart():return [box(0,0,1.35,1.35,.16,2.7,black,.12),box(0,-.075,1.35,1.2,.03,2.5,screen,.08)]+[box(-.4+i*.27,-.1,2.3-j*.3,.19,.03,.19,(brass,red,page,blue,green)[(i*2+j*3)%5],.05) for i in range(4) for j in range(6)]
def telescope():return [cyl(.26,1.6,brass,z=0),cyl(.2,1.2,brass,z=1.2),cyl(.31,.14,brass,z=-.8),cyl(.25,.1,brass,z=1.8)]
# ---- arrangement
P=lambda px,py:((px-600)/100,(1920-py)/100)
def put(os,px,py,y=0,rx=0,ry=0,rz=0,s=1):x,z=P(px,py);return grp(os,x,y,z,rx,ry,rz,s)
put(computer(),606,1272,.2,0,0,-9,.94)
put(tv(),420,1330,.5,0,-8,17,.8);put(smart(),738,1295,-.2,-14,11,-14,.72);put(phone(),842,1335,-.2,0,8,-22,.72)
put(keyboard(),560,1300,-1.4,30,4,-6,.8)
put(loco(),742,1560,-.8,-3,2,30,.92)
put(gramo(),268,1520,-.4,0,-3,24,.86);put(bulb(),478,1462,-1.5,10,24,0,.72);put(gear(1.1,.25,18,brass),925,1420,.4,0,0,18)
put(press(),130,1735,.6,0,-7,20,.85);put(clock(),452,1610,-2.0,-8,8,12,.86);put(globe(),960,1640,-1.4,0,16,0,.8);put(telescope(),250,1590,-1.9,20,62,0,.75)
x=0
for l,d,h,c,px,py,rz,ry in((2.5,1.8,.5,red,330,1735,14,2),(2.2,1.6,.42,green,345,1688,-8,1),(2.3,1.7,.4,blue,325,1648,24,-2),(1.9,1.4,.36,oak,1000,1540,-20,-6),(2.4,1.7,.5,red,800,1735,-24,3),(2.1,1.5,.4,green,812,1690,10,2),(1.8,1.3,.34,blue,560,1300,20,0),(2,1.5,.45,green,640,1650,20,3)):put(book(l,d,h,c),px,py,-1.3,0,ry,rz)
put(wheel(),610,1850,-3.4,-10,6,14,.95);put(column(),60,1880,-2.4,0,78,-18,1);put(globe(),385,1790,-2.6,0,-20,0,.62);put(tablet(),850,1925,-3.2,-12,9,-14,1.0);put(amphora(),1000,1925,-2.8,0,9,0,1.02);put(gear(.9,.22,14,iron),215,1800,-3.2,-15,0,10)
put(column(2.0),1050,1790,.2,0,-12,0,1.1);put(gear(.55,.16,12,brass),700,1690,-2.8,-10,0,0);put(gear(.7,.16,16,brass),120,1500,.6,0,0,-20)
# rubble core
def rock(x,y,z,r):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=r);o=bpy.context.object;fin(o,stone,0,False);t=bpy.data.textures.new('t','VORONOI');t.noise_scale=r*.75;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=r*.55;o.location=(x,y,z);o.scale=(1,.8,random.uniform(.6,.9));o.rotation_euler=[random.uniform(0,6) for _ in range(3)]
for i in range(46):
    z=random.uniform(-.5,5.6);hw=5.6-z*.62;rock(random.uniform(-hw,hw*.92)-.1,random.uniform(.8,2.6),z,random.uniform(.7,1.25))
rock(0,2.2,2.2,3.6);rock(0,2,5.2,1.5)
# ---- light: the star, upper left
def area(loc,tgt,e,size,col):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-9,-9,17),(0,0,4),5200,1.6,(1,.86,.62));area((11,-7,9),(1,0,3),420,7,(.42,.55,.8));area((6,9,13),(0,0,5),1500,3,(1,.62,.36))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.115,.14,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=(-.6,-45,7.4);co.rotation_euler=(pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=150;c.shift_y=2.2/10.8
r=sc.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=1536,2732;r.resolution_percentage=PCT;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath=OUT
sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.view_settings.view_transform='AgX'
r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=0,1,0,.55
bpy.ops.render.render(write_still=True)
