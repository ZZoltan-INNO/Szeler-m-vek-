import sys;sys.path.insert(0,'./')
from world import *
def base(z=0):
    reset();light((42,10,-40),3.4,(1,.92,.8),amb=1.2)
    m=mesh([(-30,-30,z),(30,-30,z),(30,30,z),(-30,30,z)],[(0,1,2,3)],mat('white'),sub=0);m.is_shadow_catcher=True;m.pass_index=0
def heart(loc,s,col='pink',rot=0,par=None):
    e=empty(loc,par,s=s);e.rotation_euler=(0,rot,0);pts=[]
    vs=[];n=48
    for i in range(n):
        t=i/n*2*math.pi;pts.append((16*math.sin(t)**3/16,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16))
    for k,(sc,y) in enumerate(((.55,-.34),(.86,-.24),(1,0),(.86,.24),(.55,.34))):vs+=[(x*sc,y,z*sc) for x,z in pts]
    fs=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(4) for i in range(n)]+[tuple(range(n)),tuple(range(4*n,5*n))]
    mesh(vs,fs,mat(col),e,sub=2);return e
def bubble(loc,w,h,col,tail=-1,icon='dots',ic='ink'):
    e=empty(loc);b=box((0,0,0),(w,.34,h),mat(col),e,bev=.17)
    o=mesh([(tail*w*.12,-.1,-h*.42),(tail*w*.34,-.1,-h*.42),(tail*w*.42,-.08,-h*.86),(tail*w*.12,.1,-h*.42),(tail*w*.34,.1,-h*.42),(tail*w*.42,.08,-h*.86)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],mat(col),e,sub=0)
    if icon=='dots':
        for x in(-.26,0,.26):ball((x*w,-.19,0),.085*min(w,1.3),mat(ic),e)
    elif icon=='heart':heart((0,-.2,-.02),h*.3,ic,par=e)
    elif icon=='sun':
        ball((0,-.2,0),(h*.2,.07,h*.2),mat(ic),e)
        for k in range(8):a=k*math.pi/4;tube([(math.cos(a)*h*.28,-.2,math.sin(a)*h*.28),(math.cos(a)*h*.37,-.2,math.sin(a)*h*.37)],.028,mat(ic),e)
    elif icon=='lines':
        for z,l in((.16,.62),(0,.5),(-.16,.34)):tube([(-w*.31,-.19,z*h*1.2),(-w*.31+w*l,-.19,z*h*1.2)],.035,mat(ic),e)
    return e
def rug(loc,r,cols,ry=.7):
    for i,c in enumerate(cols):ball((loc[0],loc[1],loc[2]+.012*i),(r*(1-i*.2),r*ry*(1-i*.2),.035),mat(c,'felt'),seg=64)
def pot(loc,s,n=7):
    cyl((loc[0],loc[1],loc[2]+.22*s),.2*s,.44*s,mat('coral'),r2=.27*s)
    for i in range(n):leaf((loc[0],loc[1],loc[2]+.44*s),.75*s,.27*s,(0,-.95+.1*(i%3),i*2.4),['leaf','leaf2','leafd'][i%3],droop=.5)
def door(loc,open_=0):
    e=empty(loc)
    for x in(-.62,.62):box((x,0,1.05),(.14,.24,2.1),mat('white','wood'),e)
    box((0,0,2.14),(1.5,.28,.16),mat('white','wood'),e);h=empty((-.54,0,0),e);h.rotation_euler=(0,0,open_);box((.54,0,1.03),(1.06,.1,2.02),mat('coral','wood'),h);ball((.94,-.1,1.0),.06,mat('sun'),h);cyl((.54,-.05,1.5),.2,.06,mat('#FFE3A3'),h,(math.pi/2,0,0));return e
def S_talk():
    base()
    person((-1.35,0,0),1,0,0,'blue','ink',.62,style=4,adult=True,al=(12,8),ar=(48,38),head=(0,0,.12))
    person((-.42,-.45,0),.98,0,2,'sun','leafd',.35,style=1,al=(60,-4),ar=(120,20),head=(-.12,0,.2))
    person((1.12,0,0),1,1,1,'white','leafd',-.62,style=2,adult=True,apron='leaf2',al=(55,40),ar=(12,8),head=(0,0,-.1))
    bubble((-1.62,.25,3.02),1.45,.95,'pink',1,'dots','white');bubble((1.3,.2,3.1),1.6,1.05,'sun',-1,'heart','coral')
    tube([(-.1,-.62,.0+.12),(.05,-.7,.12)],.02,mat('white'));bear((.32,-.75,0),.42);pot((2.35,.35,0),1.15)
    rug((0,0,0),2.6,['mint','cream','mint'],.45);cam((0,-10.5,2.35),(0,0,1.78),52)
def bear(loc,s,rz=0):
    e=empty(loc,s=s,rz=rz);m=mat('#C98F5A','felt');l=mat('#F0D3A8','felt');ball((0,0,.42),(.36,.32,.42),m,e);ball((0,-.2,.4),(.22,.16,.26),l,e);ball((0,-.02,1.0),.32,m,e);ball((0,-.27,.93),(.14,.1,.11),l,e);ball((0,-.37,.97),.04,mat('ink'),e)
    for x in(-1,1):ball((x*.24,0,1.27),.12,m,e);ball((x*.12,-.27,1.07),.035,mat('ink'),e);ball((x*.36,-.12,.55),(.12,.12,.22),m,e,(0,x*.5,0));ball((x*.22,-.3,.12),(.14,.2,.13),m,e)
def S_move():
    base()
    for i,(c,r) in enumerate((('coral',1.25),('sun',1.0),('leaf',.76),('sky',.53))):tube([(r*math.cos(a),.1,r*math.sin(a)+.1) for a in [k*math.pi/14 for k in range(15)]],.125,mat(c,'wood'))
    person((0,.1,1.42),.82,2,1,'pink','blue',.1,style=3,al=(105,0),ar=(105,0),head=(.05,0,0));ball((1.75,-.35,.36),.36,mat('sun'));tube([(1.75+.37*math.cos(a),-.35+.0,.36+.37*math.sin(a)) for a in [k*math.pi/12 for k in range(24)]],.035,mat('coral'),cyc=True)
    block((-1.75,-.4,0),.42,'sky',rz=.3);block((-1.72,-.4,.42),.36,'pink',rz=-.1);cam((0,-9.6,2.0),(0,0,1.42),74)
def S_book():
    base();ball((0,.55,.55),(1.55,.8,.75),mat('sky','felt'),seg=64);rug((0,-.2,0),1.9,['cream','sun'],.6)
    person((-.42,-.12,.12),.98,1,0,'white','leafd',.22,style=2,adult=True,sit=True,al=(8,62),ar=(8,62),apron='leaf2',head=(.1,0,.2))
    person((.85,-.35,.1),.86,4,3,'coral','blue',-.32,style=5,sit=True,al=(10,40),ar=(10,40),head=(.12,0,-.2))
    b=empty((-.22,-.98,.72),rz=.22);b.rotation_euler=(-.7,0,.22)
    for x in(-1,1):box((x*.27,0,0),(.52,.05,.62),mat('coral'),b,(0,0,x*.18),.02);box((x*.26,-.04,0),(.47,.05,.56),mat('white'),b,(0,0,x*.18),.02);
    ball((-.26,-.09,.05),(.13,.02,.13),mat('sun'),b);heart((.26,-.09,.02),.13,'pink',par=b)
    bubble((1.15,.5,2.55),1.1,.75,'sun',-1,'dots','ink');bubble((-1.35,.4,2.6),.85,.6,'pink',1,'heart','white');cam((0,-9.6,2.1),(0,0,1.4),74)
def S_feel():
    base();rug((0,0,0),1.8,['pink','cream','pink'],.6)
    person((-.46,0,0),1.08,0,2,'mint','coral',.55,style=1,al=(20,10),ar=(62,48),head=(0,.1,.05));person((.46,0,0),1.08,3,4,'sun','blue',-.55,style=3,al=(62,48),ar=(20,10),head=(0,-.1,-.05))
    heart((0,.2,2.35),.52,'coral',.1);heart((-1.05,.25,2.05),.2,'pink',-.25);heart((1.1,.2,2.2),.24,'pink',.25);bear((1.5,-.3,0),.62,-.4);cam((0,-9.6,2.0),(0,0,1.38),74)
def S_self():
    base()
    cyl((0,-.55,.78),1.25,.12,mat('wood','wood'),bev=.05)
    for x,y in((-.85,-1.0),(.85,-1.0),(-.8,.0),(.8,.0)):cyl((x,y,.36),.075,.74,mat('white','wood'),r2=.09)
    person((0,.55,.38),1.05,4,3,'blue','sun',0,style=0,al=(28,64),ar=(100,50),head=(.1,0,0))
    cyl((0,-.65,.9),.42,.05,mat('white'));cyl((0,-.65,.99),.2,.2,mat('coral'),r2=.33);ball((0,-.65,1.08),(.29,.29,.07),mat('sun'));
    for k in range(6):ball((.17*math.cos(k*1.05),-.65+.17*math.sin(k*1.05),1.13),.055,mat(['leaf','coral'][k%2]),seg=16)
    s=empty((.64,.13,1.38));s.rotation_euler=(.1,.3,0);tube([(0,0,-.34),(0,0,.1)],.035,mat('leafd'),s);ball((0,0,.24),(.12,.06,.16),mat('leafd'),s)
    cyl((-.75,-.75,1.0),.12,.3,mat('sky'),r2=.15);ball((.8,-.85,.96),.15,mat('red'));leaf((.8,-.85,1.1),.2,.09,(0,-.7,.4),'leaf');cam((0,-9.6,2.45),(0,0,1.36),74)
def S_make():
    base()
    for a,b in(((-1.45,.2,0),(-1.0,.35,2.2)),((-.15,.2,0),(-.6,.35,2.2)),((-.8,.95,0),(-.8,.35,2.2))):tube([a,b],.055,mat('wood','wood'))
    box((-.8,.12,1.42),(1.5,.07,1.2),mat('white'),rot=(-.08,0,0));box((-.8,.05,.8),(1.55,.2,.07),mat('wood','wood'))
    ball((-1.15,.02,1.72),(.17,.04,.17),mat('sun'));tube([(-1.4,.05,1.15),(-1.05,.05,1.35),(-.8,.05,1.15),(-.5,.05,1.38),(-.22,.05,1.15)],.055,mat('leaf'));tube([(-.75,.03,1.62),(-.55,.03,1.8),(-.35,.03,1.62)],.045,mat('coral'))
    person((.42,-.3,0),1.08,1,1,'coral','blue',.75,style=2,al=(82,30),ar=(25,20),head=(0,0,.25));tube([(-.28,-.52,1.02),(-.42,-.3,1.28)],.025,mat('wood','wood'));ball((-.44,-.27,1.32),.06,mat('coral'))
    for i,c in enumerate(('red','sun','leaf','sky','lilac')):box((1.0+i*.2,-.95,.14),(.16,.62-.07*i,.05),mat(c),bev=.02)
    for y in(-.74,-1.14):box((1.4,y,.06),(1.05,.07,.1),mat('wood','wood'))
    for i,c in enumerate(('sky','pink','sun')):cyl((-1.55+i*.36,-.85,.13),.13,.26,mat('white'));ball((-1.55+i*.36,-.85,.25),(.11,.11,.04),mat(c))
    cam((0,-9.6,2.1),(0,0,1.32),74)
def S_find():
    base();ball((.55,-.1,-.12),(1.7,1.0,.34),mat('grass','felt'),seg=64)
    leaf((.05,-.1,.2),1.9,.7,(0,-.32,.12),'leaf',droop=.25);tube([(.05,-.1,.2),(-.05,-.05,.05),(-.05,0,-.1)],.06,mat('leafd'))
    e=empty((1.02,-.12,.88),rz=.5);ball((0,0,0),(.42,.36,.33),mat('red'),e);ball((-.36,-.04,-.02),.2,mat('ink'),e);tube([(0,-.0,.335),(.2,0,.3),(.4,0,.08)],.018,mat('ink'),e,False)
    for x,y,z in((-.08,-.22,.24),(.18,-.22,.2),(.04,-.34,.02),(.28,-.24,.02),(-.1,.2,.26),(.16,.2,.22)):ball((x,y,z),.062,mat('ink'),e,seg=16)
    for y in(-.1,.1):tube([(-.45,y,.1),(-.55,y*1.5,.3)],.014,mat('ink'),e);ball((-.55,y*1.5,.32),.03,mat('ink'),e,seg=10)
    for y in(-.1,.06):ball((-.53,y-.02,.03),.045,mat('white'),e,seg=14);ball((-.565,y-.04,.03),.022,mat('ink'),e,seg=10)
    person((-1.0,-.1,0),1.08,2,1,'sun','leafd',.95,style=0,al=(20,15),ar=(68,62),head=(-.05,0,.05))
    m=empty((-.08,-.72,1.12));m.rotation_euler=(math.pi/2-.1,.35,.5);tube([(.3*math.cos(a),.3*math.sin(a),0) for a in [k*math.pi/10 for k in range(20)]],.05,mat('wood','wood'),m,cyc=True);tube([(-.24,-.24,0),(-.5,-.5,0)],.055,mat('coral'),m)
    for x,y,c in((1.9,-.5,'pink'),(-.1,-.95,'white'),(1.5,-.85,'sun')):flower((x,y,.0),.12,c,stem=.42)
    for k in range(9):tuft((R.uniform(-.7,2),R.uniform(-.9,.4),.1),.26)
    cam((.2,-9.6,2.0),(.2,0,1.2),74)
def S_settle(k):
    base();door((1.95,.75,0),[0,0,1.0,0][k]);rug((-.75,-.1,0),1.75,['mint','cream','mint'],.55)
    for i,(x,z,c) in enumerate(((-.5,0,'sun'),(-.18,0,'coral'),(-.34,.28,'sky'))):block((x-.55,-.95,z),.28,c,rz=.15*i)
    pot((-2.75,.6,0),1.25)
    if k==0:
        person((-1.75,.1,0),1,0,0,'blue','ink',.5,style=4,adult=True,al=(12,5),ar=(42,25));person((-.75,-.2,0),.98,0,2,'sun','leafd',.25,style=1,al=(66,0),ar=(20,10));person((.55,.1,0),1,1,1,'white','leafd',-.5,style=2,adult=True,apron='leaf2',al=(45,45),ar=(12,5));bubble((.95,.3,2.95),1.0,.68,'sun',-1,'dots','ink')
    if k==1:
        person((-1.85,.3,.12),1,0,0,'blue','ink',.45,style=4,adult=True,sit=True,al=(15,35),ar=(15,35),head=(.05,0,.1));person((-.55,-.25,.05),.98,0,2,'sun','leafd',0,style=1,sit=True,al=(15,55),ar=(15,55),head=(.12,0,0));person((.6,.2,.12),1,1,1,'white','leafd',-.5,style=2,adult=True,sit=True,apron='leaf2',al=(30,55),ar=(15,35),head=(.05,0,-.1))
    if k==2:
        person((1.95,.2,0),1,0,0,'blue','ink',-.25,style=4,adult=True,al=(150,5),ar=(12,5));person((-.35,-.2,0),.98,0,2,'sun','leafd',.5,style=1,al=(20,10),ar=(140,10),head=(-.05,0,.25));person((-1.35,.1,0),1,1,1,'white','leafd',.45,style=2,adult=True,apron='leaf2',al=(12,5),ar=(48,25),head=(0,0,.1));heart((.8,.3,2.65),.26,'pink',.15)
    if k==3:
        person((-.25,-.15,.05),.98,0,2,'sun','leafd',.1,style=1,sit=True,al=(150,5),ar=(150,5),head=(-.03,0,0));person((-1.55,.2,.12),1,1,1,'white','leafd',.4,style=2,adult=True,sit=True,apron='leaf2',al=(15,35),ar=(45,55),head=(.05,0,.1));person((.95,-.1,.05),.9,3,4,'coral','blue',-.35,style=3,sit=True,al=(15,55),ar=(15,55));heart((-.85,.4,2.55),.28,'coral');heart((-.35,.4,2.85),.16,'pink',.3)
    cam((-.3,-11.2,2.5),(-.3,0,1.5),57)
def S_team(k):
    base()
    a=[dict(sk=0,hr=2,shirt='white',pants='leafd',style=4,apron='leaf2'),dict(sk=1,hr=1,shirt='sun',pants='blue',style=2,apron='white'),dict(sk=4,hr=3,shirt='coral',pants='ink',style=5,apron='mint')][k]
    person((0,0,0),1,rz=[.12,-.05,-.14][k],adult=True,al=[(20,30),(142,8),(14,48)][k],ar=[(14,48),(14,30),(20,30)][k],**a)
    if k==0:heart((.0,-.72,.98),.17,'pink')
    if k==1:pot((.85,.2,0),.9)
    if k==2:bear((-.02,-.72,.78),.42)
    cam((0,-7.6,1.95),(0,0,1.42),80)
def S_rooms():
    reset();light((38,8,-32),3.2,(1,.92,.8),amb=1.25);m=mesh([(-30,-30,-.12),(30,-30,-.12),(30,30,-.12),(-30,30,-.12)],[(0,1,2,3)],mat('white'),sub=0);m.is_shadow_catcher=True;m.pass_index=0
    W=6.4;D=2.6;H=2.5
    box((0,0,-.06),(W+.3,D+.3,.12),mat('white','wood'));
    for x,c in((-1.6,'wood'),(1.6,'wood')):
        for i in range(8):box((x,-D/2+.16+i*.325,.02),(3.1,.3,.06),mat(['wood','#E3B37C'][i%2],'wood'),bev=.015)
    box((-1.6,D/2,H/2),(3.2,.12,H),mat('#FFE2B0'),bev=.02);box((1.6,D/2,H/2),(3.2,.12,H),mat('#CFEAF2'),bev=.02)
    for x in(-3.2,0,3.2):box((x,0,H/2),(.14,D+.1,H),mat('white','wood'),bev=.03)
    # roof
    for sx in(-1,1):
        r=empty((0,0,H+1.55));sl=math.atan2(1.45,W/2+.1);r.rotation_euler=(0,sx*sl,0);ln=math.hypot(1.45,W/2+.1)+.2;box((sx*ln/2,0,0),(ln,D+.4,.12),mat('leafd','wood'),r)
        for i in range(13):
            for j in range(9):ball((sx*(.15+i*.285),-(D+.4)/2+(j+.25+(i%2)*.5)*(D+.4)/9.5,.08),(.2,.16,.055),mat(R.choice(['leaf','leaf','leaf2','leafd'])),r,(0,sx*.12,0),16)
    g=mesh([(-W/2-.05,.9,H),(W/2+.05,.9,H),(0,.9,H+1.45)],[(0,1,2)],mat('cream'),solid=.1,sub=0);box((0,0,H+.03),(W+.2,D+.1,.12),mat('white','wood'))
    cyl((0,.8,H+.68),.36,.1,mat('white','wood'),None,(math.pi/2,0,0));cyl((0,.76,H+.68),.28,.1,mat('#FFD27A','glow'),None,(math.pi/2,0,0));bean((0,.62,H+.66),.17)
    bear((-1.5,.35,H+.09),.42,.3);block((1.1,.3,H+.09),.26,'pink');block((1.42,.35,H+.09),.26,'sky');block((1.25,.32,H+.35),.24,'sun')
    # left room: play
    rug((-1.7,-.25,.06),1.12,['pink','cream','pink'],.7)
    box((-2.55,1.0,.55),(.95,.36,1.0),mat('white','wood'));
    for z in(.32,.72):
        for i in range(6):box((-2.9+i*.13,.86,z),(.09,.2,.24+.04*(i%3)),mat(['coral','sun','leaf','sky','pink','lilac'][i]),bev=.01)
    def win(x,col='#BFE6F7'):
        box((x,D/2-.07,1.62),(.95,.06,.85),mat(col,'glow') if 0 else mat(col));
        for a in((x,2.05,1.1,.08),(x,1.18,1.15,.1),(x-.5,1.62,.08,.9),(x+.5,1.62,.08,.9),(x,1.62,.05,.85),(x,1.62,.95,.05)):box((a[0],D/2-.12,a[1]),(a[2],.08,a[3]),mat('white','wood'),bev=.015)
        for s in(-1,1):
            for k in range(3):tube([(x+s*(.5+.08*k),D/2-.2,2.14),(x+s*(.54+.08*k),D/2-.22,1.6),(x+s*(.5+.09*k),D/2-.2,1.05)],.06,mat('coral' if x<0 else 'leaf2','felt'))
    win(-1.25);win(.85)
    person((-2.05,-.15,.12),.62,1,1,'white','leafd',.45,style=2,adult=True,sit=True,apron='leaf2',al=(15,45),ar=(40,60),head=(.08,0,.1));person((-1.2,-.35,.1),.6,0,2,'sun','leafd',-.35,style=1,sit=True,al=(20,60),ar=(20,60),head=(.12,0,0));person((-.55,.2,.06),.6,3,4,'coral','blue',-.5,style=3,al=(120,10),ar=(20,10))
    for x,z,c in((-1.68,.08,'sky'),(-1.5,.08,'coral'),(-1.6,.26,'sun')):block((x,-.72,z),.18,c,rz=.2)
    # right room: table and beds
    cyl((1.15,-.3,.5),.62,.08,mat('wood','wood'))
    for a in range(4):cyl((1.15+.42*math.cos(a*1.57+.78),-.3+.42*math.sin(a*1.57+.78),.26),.045,.45,mat('white','wood'))
    person((.62,.28,.14),.6,4,3,'blue','sun',.35,style=0,al=(25,55),ar=(25,55),head=(.1,0,0));person((1.65,.3,.14),.6,2,1,'mint','coral',-.3,style=2,al=(25,55),ar=(110,30))
    for x,c in((.85,'coral'),(1.42,'leaf')):cyl((x,-.35,.57),.13,.03,mat('white'));ball((x,-.35,.6),(.09,.09,.04),mat(c))
    for i,(y,c) in enumerate(((.75,'sky'),(-.35,'pink'))):
        box((2.55,y,.24),(1.0,.62,.2),mat('white','wood'));box((2.55,y,.38),(.92,.55,.12),mat('white','felt'));box((2.68,y,.44),(.66,.6,.12),mat(c,'felt'),bev=.05);ball((2.2,y,.5),(.14,.2,.08),mat('cream','felt'))
    ball((2.2,-.35,.62),.17,mat(SKIN[0]));ball((2.17,-.33,.67),(.18,.18,.15),mat(HAIR[3]));bear((2.6,.7,.48),.26,.3)
    for x,c in((-1.6,'sun'),(1.6,'coral')):tube([(x,0,H),(x,0,H-.35)],.015,mat('ink'),None,False);cyl((x,0,H-.45),.24,.2,mat(c),r2=.08);ball((x,0,H-.55),.08,mat('#FFE3A3','glow'))
    pot((.32,1.0,.05),.62)
    cam((1.2,-13.2,3.7),(0,0,1.95),53)
    for x in(-1.6,1.6):
        l=bpy.data.lights.new('a','AREA');l.energy=120;l.size=2.4;l.color=(1,.93,.82);o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);o.location=(x,-4.2,2.6);o.rotation_euler=(math.radians(78),0,0)
SC=dict(talk=(S_talk,1500,1000),move=(S_move,900,900),book=(S_book,900,900),feel=(S_feel,900,900),self=(S_self,900,900),make=(S_make,900,900),find=(S_find,900,900),
 set0=(lambda:S_settle(0),1200,840),set1=(lambda:S_settle(1),1200,840),set2=(lambda:S_settle(2),1200,840),set3=(lambda:S_settle(3),1200,840),team0=(lambda:S_team(0),720,900),team1=(lambda:S_team(1),720,900),team2=(lambda:S_team(2),720,900),rooms=(S_rooms,1600,1200))
if __name__=='__main__':
    sc=float(sys.argv[1]);sm=int(sys.argv[2]);pre=sys.argv[3]
    for n in sys.argv[4:]:
        f,w,h=SC[n];f();setup(int(w*sc),int(h*sc),sm,True);shot(pre+n);print('DONE',n,flush=True)
