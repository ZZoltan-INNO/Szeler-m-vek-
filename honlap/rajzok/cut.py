import os
import sys,json,time
import hero
from hero import *
from bpy_extras.object_utils import world_to_camera_view as w2c
hero.CUT=True
build(1,0);frame('d');setup(1920,1080,8)
s=bpy.context.scene;cam_=s.camera;cam_.data.dof.use_dof=False;s.render.use_persistent_data=True
bpy.context.view_layer.update()
O=[o for o in s.objects if 'lay' in o];L=sorted(set(o['lay'] for o in O))
def scr(v):q=w2c(s,cam_,v);return [q.x*1920,(1-q.y)*1080]
piv={k:scr((e.matrix_world@v) if e else v) for k,(e,v) in PIV.items()}
piv['bab']=scr(Vector((BX,.12,.05)));piv['ut']=[scr(path(i/40)) for i in range(41)]
VINE=[l for l in L if l.startswith(('szar','szik','level','virag','huvely','inda','katica','csucs'))]
HOUSE=[l for l in L if l.startswith(('haz','korlat','lanyka','hinta'))]
JOB={'bg0':dict(show=['bg'],off=VINE+HOUSE),'bg1':dict(show=['bg'],off=[])}
JOB['bab0']=dict(show=['bab'],off=VINE+HOUSE);JOB['bab1']=dict(show=['bab'],off=[])
for l in L:
    if l in('bg','bab') or l.endswith(('_eye','_lid')):continue
    if l.endswith('_head'):
        n=l[:-5];JOB[l]=dict(show=[l,n+'_eye']);JOB[l+'b']=dict(show=[l,n+'_lid'])
    else:JOB[l]=dict(show=[l],hold=['haz'] if l=='korlat' else [])
only=sys.argv[1:] or list(JOB)
P=2;PAD=16;meta=json.load(open(OUT+'cut/meta.json')) if os.path.exists(OUT+'cut/meta.json') else dict(box={})
meta['piv']=piv
dg=bpy.context.evaluated_depsgraph_get()
def bbox(ls):
    X=[]
    for o in O:
        if o['lay'] in ls:
            ev=o.evaluated_get(dg)
            for c in ev.bound_box:X.append(scr(o.matrix_world@Vector(c)))
    return [max(0,min(x[0] for x in X)-PAD),max(0,min(x[1] for x in X)-PAD),min(1920,max(x[0] for x in X)+PAD),min(1080,max(x[1] for x in X)+PAD)]
for n in only:
    t0=time.time();j=JOB[n];off=set(j.get('off',[]));sh=set(j['show']);hold=set(j.get('hold',[]))
    for o in O:
        l=o['lay'];lid=l.endswith('_lid') and l not in sh
        o.hide_render=lid or l in off or (l=='csucs' and l not in sh) or (l.endswith('_eye') and n.endswith('_headb'))
        o.visible_camera=l in sh or l in hold;o.is_holdout=l in hold
    r=s.render;bg=n[:2]=='bg';b=[0,0,1920,1080] if bg else bbox(sh);b=[int(b[0]),int(b[1]),int(math.ceil(b[2])),int(math.ceil(b[3]))]
    r.use_border=not bg;r.use_crop_to_border=True;r.border_min_x=b[0]/1920;r.border_max_x=b[2]/1920;r.border_min_y=1-b[3]/1080;r.border_max_y=1-b[1]/1080
    shot('cut/'+n,P,8);meta['box'][n]=b;json.dump(meta,open(OUT+'cut/meta.json','w'));print('LAYER',n,b,round(time.time()-t0,1),flush=True)
