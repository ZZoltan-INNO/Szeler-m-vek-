import sys;sys.path.insert(0,'./')
from world import *
CUT=False
BX=2.75
def path(t):
    a=t*math.pi*2.3+.6;r=.62*(1-.35*t)*min(1,t*5)
    return Vector((BX+.05+r*math.cos(a)+.12*t,.35+r*.75*math.sin(a),.75+t*2.55))
def _people():
    up=(-.22,0,0)
    person((BX-1.95,-1.25,-.03),nm='lany',s=.68,sk=0,hr=2,shirt='pink',pants='blue',rz=.75,style=4,al=(30,20),ar=(60,55),head=(-.12,0,.1))
    person((BX-2.75,-.35,-.03),nm='nev',s=.82,sk=1,hr=0,shirt='white',pants='leafd',rz=.7,style=2,adult=True,apron='leaf2',al=(25,20),ar=(35,45),head=(-.1,0,.1))
    person((BX+1.75,-1.35,-.03),nm='fiu',s=.64,sk=4,hr=3,shirt='blue',pants='sun',rz=-.55,style=0,sit=True,al=(35,60),ar=(35,60),head=(.12,0,0))
    for x,y,z,c in((1.35,-2.05,-.08,'sun'),(1.62,-2.0,-.08,'coral'),(1.48,-2.02,.17,'sky'),(1.08,-1.85,-.08,'leaf2')):LAY[0]='fiu_kocka' if c=='sky' else 'kockak';block((BX+x,y,z),.25,c,rz=R.uniform(-.3,.3));LAY[0]='bg'
    # watering can
    LAY[0]='lany_armR';w=empty((BX-1.42,-1.42,.5),rz=.7);cyl((0,0,0),.15,.24,mat('sky'),w);tube([(.12,0,-.05),(.28,0,.06),(.36,0,.13)],[.04,.035,.05],mat('sky'),w);tube([(-.12,0,.08),(-.27,0,.05),(-.25,0,-.08),(-.13,0,-.09)],.022,mat('sky'),w,False);PIV['csepp']=(w,Vector((.38,0,.14)));LAY[0]='bg'
def face(phi,tilt=.45,yaw=0.):
    # leaf blade turned towards the viewer, growing in screen direction phi
    x=Vector((math.cos(phi),-.22,math.sin(phi))).normalized();n=Vector((yaw,-1,tilt));n=(n-x*n.dot(x)).normalized();y=n.cross(x)
    return Matrix((x,y,n)).transposed().to_euler()
def pop(T,t,d=.12):
    s=max(0,min(1,(T-t)/d));return s*(1+.22*math.sin(s*math.pi))
def pod(p,L,phi,col='leaf2'):
    d=Vector((math.cos(phi),-.1,math.sin(phi)));q=Vector((-math.sin(phi),0,math.cos(phi)))
    P=[p+d*L*u+q*L*.16*math.sin(u*math.pi) for u in(0,.12,.3,.5,.7,.88,1.)]
    with grp():
        tube(P,[.018,.05,.07,.075,.07,.045,.01],mat(col))
        for u in(.25,.42,.59,.76):ball(p+d*L*u+q*L*.16*math.sin(u*math.pi)+Vector((0,-.035,0)),.07,mat(col),seg=16)
    for u in(.25,.42,.59,.76):ball(p+d*L*u+q*L*.16*math.sin(u*math.pi)+Vector((0,-.085,.005)),.028,mat('#D3DE8F'),seg=12)
    tube([p-d*.13,p],[.02,.025],mat('leafd'))
def curl(p,s,sg,a0=.6):
    # tendril: runs out, then coils up
    P=[p];
    for k in range(1,5):P.append(p+Vector((sg*.085*k*s,-.03,.05*k*s*math.sin(a0+k*.5))))
    c=P[-1]+Vector((0,0,.13*s))
    for k in range(13):a=-math.pi/2+sg*k*.62;r=.13*s*(1-k/15);P.append(c+Vector((r*math.cos(a),-.02*k*s*.3,r*math.sin(a))))
    tube(P,[.026-.0011*k for k in range(len(P))],mat('leaf'),None,False)
def ladybug(p,s,rz=0):
    ball(p,(.1*s,.06*s,.085*s),mat('red'),rot=(0,rz,0));ball(p+Vector((math.cos(rz)*.1*s,-.01,-math.sin(rz)*.1*s)),.045*s,mat('ink'),seg=14)
    for x,z in((-.04,.03),(.03,.035),(-.01,-.035),(.05,-.02)):ball(p+Vector((x*s,-.056*s,z*s)),.014*s,mat('ink'),seg=8)
def snail(p,s):
    with grp():tube([p+Vector((.2*s,0,.02)),p+Vector((0,0,.035*s)),p+Vector((-.2*s,0,.05*s)),p+Vector((-.27*s,-.02,.17*s))],[.02*s,.05*s,.05*s,.045*s],mat('#EBCB9A'))
    ball(p+Vector((.02*s,-.01,.16*s)),(.15*s,.09*s,.14*s),mat('coral'))
    c=p+Vector((.02*s,-.1*s,.16*s));tube([c+Vector((math.cos(k*.75)*.012*k*s,0,math.sin(k*.75)*.012*k*s)) for k in range(11)],.012*s,mat('#8A4B35'),None,False)
    for x in(-.03,.03):tube([p+Vector(((-.27+x)*s,-.02,.2*s)),p+Vector(((-.29+x*2)*s,-.02,.29*s))],.01*s,mat('#EBCB9A'),None,False)
def vine(g,T,ph):
    sw=lambda i:.05*math.sin(ph*2*math.pi+i*1.7)
    n=34
    # two thinner stems winding around the main one
    LAY[0]='szar'
    for k,(off,rad,col) in enumerate(((0,.075,'leaf2'),(math.pi*.9,.055,'leafd'))):
        m=max(3,int(n*T));pts=[]
        for i in range(m+1):
            u=i/n;a=u*15+off;r=(.215-.06*u);pts.append(path(min(T,u))+Vector((r*math.cos(a),r*math.sin(a),0)))
        tube(pts,[rad*(1-.35*i/n) for i in range(m+1)],mat(col))
    # first leaves of the seedling
    c=pop(T,.02,.1)
    if c>.05:
        LAY[0]='sziklevel';PIV['sziklevel']=(None,path(.03))
        for sg in(-1,1):leaf(path(.03)+Vector((sg*.1,-.22,.02)),.42*c,.17*c,face(math.pi/2-sg*1.15,.7),'leaf2',None,.3)
    # bean leaves come in threes on a stalk
    for i in range(12):
        t=.08+i*.074;s=pop(T,t,.13)
        if s<.05:continue
        sg=-1 if i%2 else 1;p=path(t)+Vector((sg*.1,-.12,0));LAY[0]='level%02d'%i;PIV[LAY[0]]=(None,Vector(p));out=(.50+.14*((i*7)%4)/3)*s*(1-.2*t);up=.30+.25*((i*5)%3)/2;w=sw(i)
        if sg>0 and t>.35:out*=.85
        q=p+Vector((sg*out,-.22-.05*(i%3),out*up+.05));tube([p,p+Vector((sg*out*.5,-.12,out*up*.9)),q],[.035,.028,.022],mat('leaf'),None,False)
        L=(.45-.10*t)*s;col=['leaf','leaf2','leafd','leaf'][i%4];a=(.15 if sg>0 else math.pi-.15)+w
        leaf(q,L*1.12,L*.42,face(a-sg*.35,.35,sg*.15),col,None,.25)
        leaf(q+Vector((0,.03,.01)),L*.9,L*.36,face(a+sg*.95,.45),['leaf2','leaf','leaf'][i%3],None,.2)
        leaf(q+Vector((0,.02,-.02)),L*.9,L*.36,face(a-sg*1.5,.2),['leafd','leaf','leaf2'][i%3],None,.2)
    # flower clusters, buds, pods, tendrils
    for i in range(6):
        t=.12+i*.135;s=pop(T,t+.05,.12)
        if s<.05:continue
        sg=1 if i%2 else -1;p=path(t)+Vector((sg*.36,-.34,.06));LAY[0]='virag%d'%i;PIV[LAY[0]]=(None,path(t)+Vector((sg*.1,-.15,0)))
        for k,(x,z,r) in enumerate(((0,0,.105),(.15,.12,.08),(-.11,.13,.065))):flower(p+Vector((sg*x*s,-.03*k,z*s)),r*s,[('pink','white','coral')[i%3],('white','pink','sun')[i%3],'pink'][k],rot=(.55,0,sg*.2))
        ball(p+Vector((sg*.24*s,-.02,.26*s)),(.035*s,.035*s,.055*s),mat('pinkd'),seg=12);tube([path(t)+Vector((sg*.1,-.15,0)),p+Vector((sg*.1,.03,.05)),p+Vector((sg*.24*s,0,.22*s))],.014,mat('leafd'),None,False)
    for ii,(t,sg,L) in enumerate(((.30,-1,.50),(.47,1,.44),(.62,-1,.48),(.76,1,.40))):
        s=pop(T,t+.08,.14)
        LAY[0]='huvely%d'%ii;PIV[LAY[0]]=(None,path(t)+Vector((sg*.30,-.36,.10)))
        if s>.05:pod(path(t)+Vector((sg*.34,-.36,-.04)),L*s,-math.pi/2+sg*.32+sw(t*9))
    for ii,(t,sg,q) in enumerate(((.2,1,1.),(.38,-1,1.15),(.55,1,.95),(.7,-1,1.05),(.86,-1,.8))):
        s=pop(T,t+.04,.12)
        LAY[0]='inda%d'%ii;PIV[LAY[0]]=(None,path(t)+Vector((sg*.25,-.25,.05)))
        if s>.05:curl(path(t)+Vector((sg*.25,-.25,.05)),q*s*1.2,sg)
    s=pop(T,.55,.1)
    LAY[0]='katica';PIV['katica']=(None,path(.44)+Vector((-.02,-.33,0)))
    if s>.3:ladybug(path(.44)+Vector((-.02,-.33,.0)),1.0*s,.9)
def tip():
    p=path(.5);PIV['csucs']=(None,p)
    for a,L,c in((1.5,.42,'leaf2'),(2.6,.34,'leaf'),(.5,.34,'leaf')):leaf(p+Vector((0,-.2,0)),L,L*.4,face(a,.35),c,None,.2)
def build(g=1.0,ph=0.0,night=False):
    """g: growth 0..1, ph: loop phase 0..1"""
    reset()
    if night:light((55,10,-35),.55,(.62,.74,1),'#31508F','#1C2F63',.55,3,('#5B6FB5','#16264F',.0,.34))
    else:light()
    ground();hill((-9.5,12,-7),(11,5,8.0),'grass2');hill((9,14,-7),(12,5,8.7),'mint');hill((0,20,-9),(24,5,10.9),'mint')
    for x,y,z,s in((-5.6,8,.9,1),(-4.7,9,.9,.75),(6.9,8,.9,1.1),(-7.2,9,.8,1.15)):tree((x,y-1.5,z-.55),s)
    dx=math.sin(ph*2*math.pi)*.12
    LAY[0]='felho0';cloud((-2.2+dx,9,6.2),.85);LAY[0]='felho1';cloud((5.9-dx,8,5.9),.75);LAY[0]='felho2';cloud((.9+dx,10,4.9),.5);LAY[0]='bg'
    # soil + bean
    ball((BX,.3,-.02),(1.7,1.15,.16),mat('soil','felt'));
    for k in range(26):a=R.uniform(0,6.28);ball((BX+math.cos(a)*R.uniform(1.1,1.6),.2+math.sin(a)*R.uniform(.7,1),R.uniform(.02,.1)),R.uniform(.04,.1),mat('soil','felt'),seg=12)
    sq=1+.05*math.sin(min(1,g*4)*math.pi);LAY[0]='bab';b=bean((BX,.12,.5),.92);LAY[0]='bg';b.scale=(.92*sq,.92*sq,.92/sq)
    for i,(a,L) in enumerate(((-2.8,.62),(-2.35,.5),(-1.95,.42),(-1.2,.4),(-.8,.5),(-.35,.62))):
        c=Vector((BX+math.cos(a)*.66,.05+math.sin(a)*.6,.17));d=Vector((math.cos(a),math.sin(a)*.6,0));q=Vector((-d.y,d.x,0))*(1 if i%2 else -1)
        tube([c,c+d*L*.3+q*.07+Vector((0,0,-.05)),c+d*L*.62-q*.08+Vector((0,0,-.08)),c+d*L+q*.06+Vector((0,0,-.12))],[.045,.034,.022,.007],mat('#B98A63'))
        tube([c+d*L*.45+Vector((0,0,-.065)),c+d*L*.6+q*.12+Vector((0,0,-.09)),c+d*L*.8+q*.2+Vector((0,0,-.13))],[.018,.013,.005],mat('#B98A63'),None,False)
    LAY[0]='csiga';PIV['csiga']=(None,Vector((BX+.45,-1.02,.09)));snail(Vector((BX+.45,-1.02,.09)),1.05);LAY[0]='bg'
    # stalk
    Q=random.Random(3);J=[(Q.uniform(-.2,.2),Q.uniform(-.15,.15)) for _ in range(40)]
    if g>.02:
        n=26;T=min(1,g/.72);pts=[path(i/n*T) for i in range(n+1)]
        LAY[0]='szar';tube(pts,[(.17-.07*i/n)*(.35+.65*T) for i in range(n+1)],mat('leaf'))
        vine(g,T,ph);LAY[0]='csucs';CUT and tip();LAY[0]='bg'
    R.seed(11);LAY[0]='haz'
    hg=max(0,min(1,(g-.66)/.3));
    if hg>.01:
        s=hg*(1+.22*math.sin(hg*math.pi)*(1-hg*.3));top=path(1);z=top.z+.02;tl=.015*math.sin(ph*2*math.pi)
        h=empty((BX+.1,.35,z),s=s);h.rotation_euler=(0,tl,0)
        cyl((0,0,.05),1.32,.13,mat('wood','wood'),h,bev=.05);cyl((0,0,-.05),1.18,.1,mat('woodd','wood'),h)
        for k in range(18):
            a=k/18*2*math.pi
            if not(-2.0<a-2*math.pi*(a>math.pi)<-1.15):LAY[0]='korlat' if math.sin(a)<.1 else 'haz';cyl((1.22*math.cos(a),1.22*math.sin(a),.28),.035,.36,mat('white','wood'),h,bev=.01)
        ra=[(-1.12+i*(2*math.pi-.9)/22) for i in range(23)];LAY[0]='haz';tl_=lambda q:tube([(1.22*math.cos(a),1.22*math.sin(a),.48) for a in q],.045,mat('wood','wood'),h);PIV['haz']=(h,Vector((0,0,0)))
        if CUT:
            tl_(ra[4:18]);LAY[0]='korlat';tl_(ra[:6]);tl_(ra[16:]);LAY[0]='haz'
        else:tl_(ra)
        house((0,.12,.11),.92,h)
        for k in range(9):a=k/9*2*math.pi+.2;leaf((1.0*math.cos(a),1.0*math.sin(a),-.08),.85,.36,(0,.35,a),['leaf','leaf2','leafd'][k%3],h)
        if not night:person((-.82,-.72,.12),nm='lanyka',s=.42,sk=1,hr=1,shirt='sun',pants='blue',rz=.2,par=h,style=1,al=(150+14*math.sin(ph*4*math.pi),0),ar=(15,0))
        # ladder
        for x in(-.17,.17):tube([(.62+x,-1.28,.12),(.6+x,-1.42,-1.2),(.58+x,-1.5,-2.62)],.035,mat('wood','wood'),h)
        for k in range(10):tube([(.45,-1.29-.022*k,-.1-.26*k),(.79,-1.29-.022*k,-.1-.26*k)],.028,mat('woodd','wood'),h,False)
        # swing
        sa=0 if night else .28*math.sin(ph*2*math.pi);sw=empty((-1.78,-.25,-.02),h);sw.rotation_euler=(0,sa,0)
        tube([(.75,.1,.02),(0,0,.05),(-.14,0,.0)],[.1,.07,.05],mat('leaf'),h).location=(-1.75,-.25,0)
        LAY[0]='hinta_ko';PIV['hinta_ko']=(sw,Vector((0,0,0)))
        for x in(-.2,.2):tube([(x,0,0),(x,0,-1.0),(x,0,-1.98)],.018,mat('cream'),sw,False)
        box((0,0,-1.98),(.56,.24,.06),mat('coral','wood'),sw);(None if night else person((0,0,-1.97),nm='hinta',s=.46,sk=3,hr=4,shirt='mint',pants='coral',rz=.15,par=sw,style=3,al=(135,10),ar=(135,10),sit=True))
    R.seed(21);LAY[0]='bg'
    # garden people
    if night:
        ball((-4.6,16,8.3),.8,mat('#FFEFC0','glow'))
        for k in range(46):ball((R.uniform(-10,10),17,R.uniform(4.2,11)),R.uniform(.018,.05),mat('#FFF6D8','glow'),seg=8)
        for k in range(16):ball((R.uniform(-4.5,5),R.uniform(-2,1),R.uniform(.3,1.8)),.03,mat('sun','glow'),seg=8)
        for x,y,z in((BX+.1,-1.0,3.95),(BX-1.0,-1.35,.35)):
            l=bpy.data.lights.new('p','POINT');l.energy=95;l.color=(1,.72,.38);l.shadow_soft_size=.25;o=bpy.data.objects.new('p',l);bpy.context.scene.collection.objects.link(o);o.location=(x,y,z)
        box((BX-1.0,-1.1,.05),(.26,.26,.36),mat('#FFD27A','glow'));box((BX-1.0,-1.1,.27),(.32,.32,.07),mat('leafd','wood'))
    if night:pass
    else:_people()
    for k in range(9):box((-5.6+k*.36,1.6+.03*k,.28),(.17,.06,.62),mat('white','wood'),bev=.05)
    for z in(.16,.41):box((-4.16,1.72,z),(3.2,.05,.08),mat('white','wood'),rot=(0,0,.08))
    if not night:
        for n_,f_ in(('madar0',lambda:bird((-4.5,1.6,.66),1.05)),('madar1',lambda:bird((-3.75,1.6,.66),.85,math.pi,'coral')),('lepke0',lambda:butterfly((-1.0,-1.2,1.25),.95,rz=0 if CUT else .3)),('lepke1',lambda:butterfly((-4.9,-1.0,.62),.8,'lilac',0 if CUT else -.4))):LAY[0]=n_;f_()
        LAY[0]='bg';PIV.update(madar0=(None,Vector((-4.5,1.6,.62))),madar1=(None,Vector((-3.75,1.6,.62))),lepke0=(None,Vector((-1,-1.2,1.25))),lepke1=(None,Vector((-4.9,-1,.62))))
    R.seed(31)
    for k in range(34):
        x=R.uniform(-5.6,5.6);y=R.uniform(-2.8,1.2)
        if abs(x-BX)<1.7 and y>-1.3:continue
        flower((x,y,gz(x,y)-.01),R.uniform(.06,.1),R.choice(['pink','white','sun','coral','lilac']),stem=R.uniform(.14,.3))
    for k in range(46):
        x=R.uniform(-5.8,5.8);y=R.uniform(-2.9,2.2);tuft((x,y,gz(x,y)-.01),R.uniform(.14,.26))
def frame(kind):
    if kind=='d':cam((0,-15.2,2.8),(0,0,2.62),45,2.0,(BX,-.6,2))
    else:cam((BX-.1,-15.5,2.9),(BX-.1,0,3.05),50,2.4,(BX,-.6,2))
if __name__=='__main__':
    a=sys.argv
    for g,ph,n in [eval(x) for x in a[4:]]:
        build(g,ph,'night' in n);frame('d');setup(int(a[1]),int(a[2]),int(a[3]));shot(n)
