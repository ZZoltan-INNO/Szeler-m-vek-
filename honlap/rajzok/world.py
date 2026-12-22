import bpy,math,random
from mathutils import Vector,Matrix,Euler
R=random.Random(7)
OUT='./'
def hexc(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
PAL=dict(leaf='#6DBB58',leaf2='#A3D86C',leafd='#4A9A4E',pink='#F08FA3',pinkd='#D9607C',sun='#FFC43A',cream='#FFF3DC',white='#FFFDF6',sky='#8CCBEA',blue='#4E9ED0',
 wood='#D9A56B',woodd='#A8713F',soil='#A9714B',grass='#A8DB78',grass2='#8FCF6A',coral='#FF8662',lilac='#B79BE0',ink='#1E2A26',mint='#BDE6C6',red='#E8524A')
SKIN=['#FFD3B0','#EDB48A','#C68657','#8E5B3C','#FBC9A8'];HAIR=['#5B3420','#2A1B14','#D99A3C','#8C4A24','#1D1715']
_m={}
MT=[None]
def mat(col,kind='clay'):
    k=(col,kind)
    if k in _m:return _m[k]
    m=bpy.data.materials.new(kind+col);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];n.remove(b)
    d=n.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.72,.72,.72,1);l.new(d.outputs[0],n['Material Output'].inputs[0])
    m.pass_index=len(MT);MT.append((col,kind));_m[k]=m;return m
GID=[0,0];LAY=['bg'];PIV={}
class grp:
    def __enter__(s):
        GID[1]+=1
        if GID[1]==1:GID[0]+=1
    def __exit__(s,*a):GID[1]-=1
def tag(o):
    if not GID[1]:GID[0]+=1
    o.pass_index=GID[0];o['lay']=LAY[0];return o
def grouped(f):
    def g(*a,**k):
        with grp():return f(*a,**k)
    return g
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);_m.clear();_c.clear();MT[:]=[None];GID[:]=[0,0];LAY[0]='bg';PIV.clear();R.seed(7)
def fin(o,m,par=None,smooth=True):
    if m:o.data.materials.append(m)
    if smooth and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    if par:o.parent=par
    return o
def empty(loc=(0,0,0),par=None,rz=0,s=1):
    o=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(0,0,rz);o.scale=(s,)*3;o.parent=par;return o
import bmesh
_c={}
def _obj(me,loc,rot,m,par):
    o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if not me.materials:me.materials.append(None)
    o.material_slots[0].link='OBJECT';o.material_slots[0].material=m;o.parent=par;return tag(o)
def ball(loc,r,m,par=None,rot=(0,0,0),seg=32):
    r=(r,)*3 if isinstance(r,(int,float)) else r
    if seg not in _c:
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1);me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free()
        for p in me.polygons:p.use_smooth=True
        _c[seg]=me
    o=_obj(_c[seg],loc,rot,m,par);o.scale=r;return o
def _bm(f,loc,rot,m,par):
    bm=bmesh.new();f(bm);me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    return _obj(me,loc,rot,m,par)
def box(loc,size,m,par=None,rot=(0,0,0),bev=.04):
    def f(bm):
        bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=size,verts=bm.verts);bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(bev,min(size)*.45),segments=4,profile=.5,affect='EDGES')
    return _bm(f,loc,rot,m,par)
def cyl(loc,r,h,m,par=None,rot=(0,0,0),bev=.03,r2=None):
    def f(bm):
        bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=r,radius2=r if r2 is None else r2,depth=h)
        es=[e for e in bm.edges if e.is_manifold and e.calc_face_angle(0)>.9];bmesh.ops.bevel(bm,geom=es,offset=min(bev,h*.4,r*.5),segments=3,profile=.5,affect='EDGES')
    return _bm(f,loc,rot,m,par)
@grouped
def tube(pts,rad,m,par=None,caps=True,cyc=False):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=6;cu.resolution_u=10;cu.use_fill_caps=True
    sp=cu.splines.new('NURBS');sp.points.add(len(pts)-1);rad=rad if isinstance(rad,(list,tuple)) else [rad]*len(pts)
    for p,q,r in zip(sp.points,pts,rad):p.co=(*q,1);p.radius=r
    sp.order_u=min(4,len(pts));sp.use_endpoint_u=not cyc;sp.use_cyclic_u=cyc
    o=bpy.data.objects.new('t',cu);bpy.context.scene.collection.objects.link(o);cu.materials.append(m);o.parent=par;tag(o)
    if caps and not cyc:
        for q,r in((pts[0],rad[0]),(pts[-1],rad[-1])):ball(q,r,m,par,seg=20)
    return o
def mesh(vs,fs,m,par=None,solid=0,sub=1):
    me=bpy.data.meshes.new('m');me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);tag(o)
    if solid:
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=solid
    if sub:
        s=o.modifiers.new('u','SUBSURF');s.levels=sub;s.render_levels=sub
    return fin(o,m,par)
def leaf(loc,L,wid,rot,col='leaf',par=None,droop=.35):
    nu,nv=18,10;vs=[];fs=[]
    for i in range(nu+1):
        u=i/nu;w=wid*(math.sin(math.pi*min(1,u**.62))**.85)*(1-.12*u)+.004
        for j in range(nv+1):
            v=j/nv*2-1;vs.append((u*L,v*w,-droop*L*u*u+.22*w*abs(v)+.018*L*math.cos((u*7+abs(v)*1.6)*math.pi)*abs(v)))
    for i in range(nu):
        for j in range(nv):a=i*(nv+1)+j;fs.append((a,a+1,a+nv+2,a+nv+1))
    e=empty(loc,par);e.rotation_euler=rot;mesh(vs,fs,mat(col,'leaf'),e,.035*max(.5,min(1,L)));
    return e
def flower(loc,r,col,par=None,rot=(0,0,0),stem=0):
    e=empty(loc,par);e.rotation_euler=rot
    if stem:tube([(0,0,0),(r*.15,0,stem*.5),(0,0,stem)],r*.16,mat('leafd'),e,False)
    h=empty((0,0,stem),e);h.rotation_euler=(math.radians(55),0,R.uniform(-.4,.4))
    for k in range(6):a=k*math.pi/3;ball((math.cos(a)*r*.75,math.sin(a)*r*.75,0),(r*.52,r*.36,r*.16),mat(col),h,(0,0,a),20)
    ball((0,0,r*.12),r*.36,mat('sun'),h,seg=20);return e
def bean(loc,s,par=None,rot=(0,0,0)):
    e=empty(loc,par,s=s);e.rotation_euler=rot
    pts=[(-1.02,0,.06),(-.72,0,.2),(-.3,0,.02),(.12,0,-.02),(.55,0,.16),(.92,0,.3)]
    mb=bpy.data.metaballs.new('b');mb.resolution=.05;mb.render_resolution=.035;mb.threshold=.35;o=bpy.data.objects.new('bean',mb);bpy.context.scene.collection.objects.link(o)
    for (x,y,z),r in zip(pts,[.62,.78,.74,.72,.78,.66]):q=mb.elements.new();q.co=(x*.78,y,z*1.5);q.radius=r
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    b=bpy.data.objects.new('bean',me);bpy.context.scene.collection.objects.link(b);me.materials.clear();tag(b);su=b.modifiers.new('s','SMOOTH');su.iterations=12;fin(b,mat('pink','bean'),e);return e
def person(loc,s,sk=0,hr=0,shirt='sun',pants='blue',rz=0,par=None,style=0,adult=False,al=(20,0),ar=(20,0),sit=False,smile=True,apron=None,head=(0,0,0),nm=None):
    """faces -Y. al/ar: (raise degrees from hanging, forward degrees)"""
    L0=LAY[0]
    def part(x):
        if nm:LAY[0]=nm+'_'+x
    part('body');e=empty(loc,par,rz,s);S=mat(SKIN[sk]);H=mat(HAIR[hr]);C=mat(shirt,'cloth');P=mat(pants,'felt');sh=mat('white' if not adult else 'coral')
    leg=.62 if adult else .3;tor=.78 if adult else .52;hw=.30 if adult else .27
    z0=0
    if sit:
        for x in(-.13,.13):tube([(x,0,.13),(x*1.3,-.3,.15),(x*1.7,-.5,.1)],[.13,.12,.1],P,e);ball((x*1.75,-.6,.13),(.1,.12,.14),sh,e)
        z0=.06
    else:
        for x in(-.13,.13):tube([(x,0,leg+.05),(x,0,leg*.5),(x,0,.08)],[.13,.115,.1],P,e);ball((x,-.06,.07),(.11,.17,.08),sh,e)
        z0=leg
    tube([(0,0,z0+.02),(0,0,z0+tor*.35),(0,0,z0+tor*.75),(0,0,z0+tor)],[hw,hw*1.02,hw*.82,hw*.45],C,e)
    if apron:
        ball((0,-hw*.55,z0+tor*.42),(hw*.78,hw*.55,tor*.44),mat(apron,'felt'),e);box((0,-hw*1.08,z0+tor*.3),(hw*.8,.03,tor*.22),mat('white','felt'),e,bev=.02)
    A=.62 if adult else .42
    for sx,(up,fw) in((-1,al),(1,ar)):
        u=math.radians(up);f=math.radians(fw);p0=Vector((sx*hw*.78,0,z0+tor*.8));d=Vector((sx*math.sin(u)*math.cos(f*.6),-math.sin(f),-math.cos(u)*math.cos(f)));
        if d.length<.01:d=Vector((0,0,-1))
        part('armL' if sx<0 else 'armR')
        if nm:PIV[LAY[0]]=(e,Vector(p0))
        d.normalize();mid=p0+d*A*.5+Vector((sx*.05,0,-.02));p1=p0+d*A;tube([p0,mid,p1],[.115,.1,.085],C,e);ball(p1+d*.05,.095,S,e)
    part('head')
    if nm:PIV[nm+'_head']=(e,Vector((0,0,z0+tor+.03)));PIV[nm+'_body']=(e,Vector((0,0,0)))
    hr_=.40 if adult else .43;h=empty((0,0,z0+tor+hr_*.82),e);h.rotation_euler=head
    ball((0,0,0),(hr_,hr_*.94,hr_*.96),S,h,seg=48)
    for x in(-1,1):
        part('eye');ball((x*hr_*.36,-hr_*.86,hr_*.04),hr_*.092,mat('ink'),h,seg=16);ball((x*hr_*.36-.012,-hr_*.955,hr_*.085),hr_*.028,mat('white','glow'),h,seg=8)
        if nm:part('lid');tube([(x*hr_*.36+hr_*.13*u,-hr_*(.945-.05*abs(u)-.03*u*x),hr_*(.0+.06*u*u)) for u in(-1,-.5,0,.5,1)],hr_*.026,mat('ink'),h,False)
        part('head')
        ball((x*hr_*.58,-hr_*.74,-hr_*.17),(hr_*.15,hr_*.07,hr_*.1),mat('pink','felt'),h,(0,0,x*.65),16);ball((x*hr_*.98,0,0),(hr_*.12,hr_*.16,hr_*.2),S,h,seg=16)
    ball((0,-hr_*.95,-hr_*.07),hr_*.07,S,h,seg=16)
    if smile:tube([(math.sin(a)*hr_*.2,-hr_*(.955-.045*abs(a)),-hr_*.14-math.cos(a)*hr_*.17) for a in(-1.1,-.55,0,.55,1.1)],hr_*.024,mat('#9C3F3A'),h,False)
    # hair: shell covering top and back
    vs=[];fs=[];nu,nv=36,16
    for i in range(nv+1):
        for j in range(nu):
            th=j/nu*2*math.pi;front=max(0,-math.sin(th));lim=math.radians(118-62*front**1.2);ph=i/nv*lim;r=hr_*(1.09+.02*math.sin(th*9)*math.sin(ph))
            vs.append((r*math.sin(ph)*math.cos(th),r*.98*math.sin(ph)*math.sin(th),r*math.cos(ph)))
    for i in range(nv):
        for j in range(nu):a=i*nu+j;b=i*nu+(j+1)%nu;fs.append((a,b,b+nu,a+nu))
    mesh(vs,fs,H,h,.05)
    if style==1:
        for x in(-1,1):ball((x*hr_*1.12,.05,hr_*.42),hr_*.34,H,h);ball((x*hr_*.92,.02,hr_*.36),hr_*.12,mat('sun'),h,seg=16)
    elif style==2:ball((0,.08,hr_*1.22),hr_*.36,H,h)
    elif style==3:
        for k in range(26):
            a=k*2.4;p=math.acos(1-k/26*1.0);ball((math.sin(p)*math.cos(a)*hr_*1.05,abs(math.sin(p)*math.sin(a))*hr_*.95-.02 if math.cos(p)<.6 else math.sin(p)*math.sin(a)*hr_,math.cos(p)*hr_*1.08),hr_*.24,H,h,seg=16)
    elif style==4:
        for x in(-1,1):tube([(x*hr_*.85,.06,hr_*.2),(x*hr_*1.02,.05,-hr_*.5),(x*hr_*.92,.0,-hr_*1.1)],[hr_*.3,hr_*.3,hr_*.16],H,h)
        ball((0,hr_*.6,-hr_*.4),(hr_*.85,hr_*.42,hr_*.75),H,h)
    elif style==5:ball((0,hr_*.95,hr_*.35),hr_*.28,H,h);tube([(0,hr_*1.05,hr_*.3),(0,hr_*1.4,-.05),(0,hr_*1.2,-hr_*.9)],[hr_*.2,hr_*.22,hr_*.06],H,h)
    LAY[0]=L0;return e
def house(loc,s=1,par=None,rz=0,lit=True):
    e=empty(loc,par,rz,s);W,D,H=1.9,1.5,1.45;cr=mat('cream');wd=mat('wood','wood');gl=mat('#FFD27A','glow') if lit else mat('sky')
    box((0,0,H/2),(W,D,H),cr,e,bev=.08)
    # gable
    g=[(-W/2,-D/2+.02,H-.03),(W/2,-D/2+.02,H-.03),(0,-D/2+.02,H+.98),(-W/2,D/2,H-.03),(W/2,D/2,H-.03),(0,D/2,H+.98)];o=mesh(g,[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],cr,e,sub=0)
    for p in o.data.polygons:p.use_smooth=False
    # roof shingles
    sl=math.atan2(1.0,W/2);ln=math.hypot(1.0,W/2)+.28
    for sx in(-1,1):
        rr=empty((0,0,H+1.03),e);rr.rotation_euler=(0,sl*sx if sx>0 else math.pi-(-sl) if False else sl,0) if sx>0 else (0,-sl,0)
        box((sx*ln/2,0,-.02),(ln,D+.36,.07),mat('leafd','wood'),rr)
        rows=7;cols=9
        for i in range(rows):
            for j in range(cols):
                off=.5 if i%2 else 0;y=-(D+.36)/2+(j+.25+off*.5)*(D+.36)/cols
                ball((sx*(.13+i*(ln-.1)/rows+.07),y+.03,.045-.004*i),(.155,.105,.045),mat(R.choice(['leaf','leaf','leaf2','leafd'])),rr,(0,sx*.12,0),18)
    tube([(0,-D/2-.2,H+1.09),(0,0,H+1.11),(0,D/2+.2,H+1.09)],.075,mat('leafd'),e)
    def win(x,z,w=.36,h=.44):
        box((x,-D/2-.01,z),(w,.05,h),gl,e,bev=.02);
        for a in((x,z+h/2,w+.12,.07),(x,z-h/2,w+.18,.08),(x-w/2,z,.07,h),(x+w/2,z,.07,h),(x,z,.035,h),(x,z,w,.035)):box((a[0],-D/2-.045,a[1]),(a[2],.08,a[3]),mat('white','wood'),e,bev=.015)
        box((x,-D/2-.13,z-h/2-.1),(w+.14,.16,.13),wd,e,bev=.03)
        for k in range(5):ball((x-w/2+k*w/4,-D/2-.15,z-h/2),R.uniform(.05,.07),mat(['pink','sun','coral','pink','lilac'][k]),e,seg=14)
    win(-.56,.82);win(.56,.82)
    cyl((0,-D/2-.02,H+.42),.21,.07,mat('white','wood'),e,(math.pi/2,0,0));cyl((0,-D/2-.05,H+.42),.155,.06,gl,e,(math.pi/2,0,0));box((0,-D/2-.09,H+.42),(.03,.03,.31),mat('white'),e,bev=.01);box((0,-D/2-.09,H+.42),(.31,.03,.03),mat('white'),e,bev=.01)
    box((0,-D/2-.03,.43),(.46,.08,.82),mat('coral','wood'),e,bev=.05);ball((.14,-D/2-.1,.42),.035,mat('sun'),e,seg=12);cyl((0,-D/2-.075,.62),.09,.05,gl,e,(math.pi/2,0,0),.01)
    for a in(-1,1):box((a*.27,-D/2-.05,.45),(.07,.1,.92),mat('white','wood'),e,bev=.02)
    box((0,-D/2-.05,.9),(.62,.1,.08),mat('white','wood'),e,bev=.02);box((0,-D/2-.2,.05),(.7,.32,.1),wd,e)
    box((.55,.25,H+.86),(.24,.24,.7),mat('coral','brick'),e);box((.55,.25,H+1.22),(.32,.32,.09),mat('white'),e)
    return e
@grouped
def cloud(loc,s,par=None):
    e=empty(loc,par,s=s)
    for x,z,r in((-.85,0,.42),(-.35,.2,.58),(.25,.28,.66),(.8,.05,.46),(0,-.06,.6),(1.15,-.05,.28)):
        o=ball((x,R.uniform(-.1,.1),z),(r,r*.7,r*.82),mat('white','felt'),e,seg=40)
        t=bpy.data.textures.new('c','CLOUDS');t.noise_scale=.35;o.data=o.data.copy();d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.16;d.mid_level=.5
    return e
def tree(loc,s,par=None,col=('leaf','leaf2')):
    e=empty(loc,par,s=s);tube([(0,0,-.12),(.05,0,.45),(-.02,0,.95),(.03,0,1.3)],[.17,.1,.085,.05],mat('woodd','wood'),e)
    tube([(0,0,.75),(-.2,-.05,1.0),(-.34,-.05,1.2)],[.05,.04,.03],mat('woodd','wood'),e);tube([(0,0,.8),(.2,-.05,1.05),(.32,-.05,1.2)],[.05,.04,.03],mat('woodd','wood'),e)
    for k,(cx,cz,cr,n) in enumerate(((-.36,1.3,.40,13),(.38,1.32,.42,13),(.0,1.72,.56,20))):
        with grp():
            m=mat(['leafd','leaf','leaf2'][k],'crown');ball((cx,-.05*k,cz),(cr,cr*.8,cr*.9),m,e)
            for q in range(n):
                a=q/n*2*math.pi+R.uniform(-.1,.1);r=cr*R.uniform(.26,.36);ball((cx+math.cos(a)*cr*.93,-.05*k-.02,cz+math.sin(a)*cr*.84),(r,r*.7,r*.85),m,e,seg=16)
    return e
def mushroom(loc,s):
    e=empty(loc,s=s);tube([(0,0,0),(.02,0,.16),(0,0,.3)],[.07,.055,.05],mat('cream'),e)
    ball((0,0,.32),(.21,.21,.15),mat('red'),e)
    for x,y,z in((-.08,-.17,.38),(.07,-.18,.35),(0,-.12,.44),(-.15,-.1,.35),(.15,-.1,.38)):ball((x,y,z),.026,mat('white'),e,seg=12)
def bird(loc,s,rz=0,col='blue'):
    e=empty(loc,rz=rz,s=s)
    with grp():ball((0,0,.13),(.17,.12,.13),mat(col),e);ball((-.13,0,.27),.095,mat(col),e)
    ball((-.04,-.06,.09),(.1,.08,.085),mat('cream'),e);leaf((.08,-.05,.16),.3,.07,(0,.1,.25),'sky',e,.1);tube([(-.2,0,.27),(-.29,0,.25)],[.028,.004],mat('sun'),e,False)
    ball((-.165,-.075,.295),.016,mat('ink'),e,seg=10)
    for x in(-.03,.05):tube([(x,0,.03),(x,0,-.06)],.009,mat('woodd'),e,False)
def butterfly(loc,s,col='coral',rz=.3):
    e=empty(loc,rz=rz,s=s);e.rotation_euler=(.2,.35,rz)
    for sx in(-1,1):
        ball((sx*.11,0,.07),(.11,.012,.1),mat(col),e,(0,sx*-.5,0),20);ball((sx*.085,0,-.06),(.075,.012,.075),mat('sun'),e,seg=20);ball((sx*.12,-.015,.08),(.035,.01,.035),mat('cream'),e,seg=12)
        tube([(0,0,.09),(sx*.05,0,.19)],.006,mat('ink'),e,False)
    ball((0,-.01,0),(.018,.02,.11),mat('ink'),e,seg=12)
def block(loc,s,col,par=None,rz=0):return box((loc[0],loc[1],loc[2]+s/2),(s,s,s),mat(col,'wood'),par,(0,0,rz),.03)
def hill(loc,r,col):return ball(loc,r,mat(col,'felt'),seg=96)
GZ=(0,1,-30,55,38,30)
def gz(x,y):return GZ[2]+GZ[5]*math.sqrt(1-((x-GZ[0])/GZ[3])**2-((y-GZ[1])/GZ[4])**2)
def ground(col='grass'):return ball(GZ[:3],GZ[3:],mat(col,'felt'),seg=192)
@grouped
def tuft(loc,s,par=None):
    for k in range(5):
        a=R.uniform(-.5,.5);tube([loc,(loc[0]+a*s*.4,loc[1],loc[2]+s*.6),(loc[0]+a*s,loc[1],loc[2]+s)],[.02*s*2,.018*s*2,.004],mat(R.choice(['leaf','leafd','leaf2'])),par,False)
def light(sun=(48,8,-38),e=4.0,col=(1,.9,.76),sky1='#FFF1D6',sky2='#8FD0EE',amb=1.25,ang=5,vis=('#F4FBF3','#8FD3F6',.0,.27)):
    s=bpy.context.scene;l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=col;l.angle=math.radians(ang);o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=[math.radians(a) for a in sun]
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;k=w.node_tree.links;bg=n['Background'];tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');rp=n.new('ShaderNodeValToRGB')
    k.new(tc.outputs['Generated'],sp.inputs[0]);k.new(sp.outputs['Z'],rp.inputs[0]);rp.color_ramp.elements[0].position=.0;rp.color_ramp.elements[0].color=hexc(sky1);rp.color_ramp.elements[1].position=.42;rp.color_ramp.elements[1].color=hexc(sky2);k.new(rp.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=amb
    b2=n.new('ShaderNodeBackground');r2=n.new('ShaderNodeValToRGB');k.new(tc.outputs['Generated'],sp.inputs[0]);k.new(sp.outputs['Z'],r2.inputs[0]);r2.color_ramp.elements[0].position=vis[2];r2.color_ramp.elements[0].color=hexc(vis[0]);r2.color_ramp.elements[1].position=vis[3];r2.color_ramp.elements[1].color=hexc(vis[1]);k.new(r2.outputs[0],b2.inputs[0]);b2.inputs[1].default_value=1
    lp=n.new('ShaderNodeLightPath');mx=n.new('ShaderNodeMixShader');k.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);k.new(bg.outputs[0],mx.inputs[1]);k.new(b2.outputs[0],mx.inputs[2]);k.new(mx.outputs[0],n['World Output'].inputs[0])
    return o
def cam(loc,look,lens=45,f=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(focus or look)-Vector(loc)).length
    return o
def setup(w,h,sm=64,transparent=False,exp=0):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=sm;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=2;c.transmission_bounces=2;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=transparent;s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.exposure=exp;s.render.use_persistent_data=True
import json
def shot(name,scale=2,sm=8):
    s=bpy.context.scene;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_normal=True;vl.use_pass_object_index=True;vl.use_pass_material_index=True
    s.cycles.samples=sm;s.cycles.use_adaptive_sampling=False;s.render.film_transparent=True;s.cycles.max_bounces=3
    if s.camera.data.dof.use_dof:s.camera.data.dof.use_dof=False
    s.render.resolution_percentage=int(100*scale)
    im=s.render.image_settings
    try:im.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';im.exr_codec='ZIP'
    s.render.filepath=OUT+name+'.exr';bpy.ops.render.render(write_still=True)
    M=s.camera.matrix_world.to_3x3();json.dump(dict(mt=MT,right=list(M.col[0]),up=list(M.col[1])),open(OUT+name+'.json','w'))
