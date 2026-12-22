"""Turns the geometry passes into a hand-drawn picture: watercolour washes, coloured pencil, pencil line on paper."""
import sys,json,numpy as np,cv2,OpenEXR
from scipy import ndimage as ndi
cv2.setNumThreads(4)
D='./'
PAL=dict(leaf='#7FA653',leaf2='#B4C76A',leafd='#4F7F4B',pink='#E88F95',pinkd='#C95F6E',sun='#EFB54A',cream='#F8E9CB',white='#FBF6EA',sky='#8FBFD2',blue='#4F87A8',wood='#C99A66',woodd='#94663F',soil='#96694A',grass='#BBCB7C',grass2='#9DBB69',coral='#E27A57',lilac='#A995C4',ink='#33302E',mint='#C3D8B4',red='#CF5143')
hx=lambda h:np.array([int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)],np.float32)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fbm(h,w,scale,rng,oct=4):
    o=np.zeros((h,w),np.float32);a=1;t=0
    for i in range(oct):
        s=max(1.,scale/2**i);g=rng.standard_normal((int(h/s)+4,int(w/s)+4)).astype(np.float32)
        o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);t+=a*a;a*=.55
    return (o/np.sqrt(t)/.75).astype(np.float32)
def lic(vx,vy,n,L):
    n=n.astype(np.float32)
    h,w=n.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);acc=n.copy()
    for sg in(1,-1):
        x,y=xx.copy(),yy.copy()
        for i in range(L):
            ax=cv2.remap(vx,x,y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE);ay=cv2.remap(vy,x,y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
            x+=sg*ax*2;y+=sg*ay*2;acc+=cv2.remap(n,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    acc-=acc.mean();return (acc/acc.std()).astype(np.float32)
def load(name):
    P={}
    f=OpenEXR.File(D+name+'.exr',separate_channels=True)
    for p in f.parts:
        for k,v in p.channels.items():P[k.replace('ViewLayer.','')]=v.pixels
    return P,json.load(open(D+name+'.json'))
def paint(name,seed=1,transparent=False,night=False,out=None,final=.5,ref=None,div=2000,S=None,lines=None,only_lines=False):
    rng=np.random.default_rng(seed);P,J=load(name);mt=J['mt']
    oid=np.rint(P['Object Index.X']).astype(np.int32);mid=np.rint(P['Material Index.X']).astype(np.int32);mid[oid==0]=0;z=P['Depth.Z'].copy();z[z>1e4]=1e4
    rgb=np.stack([P['Combined.'+c] for c in 'RGB'],-1);A=P['Combined.A'];R=np.array(J['right'],np.float32);U=np.array(J['up'],np.float32)
    N=np.stack([P['Normal.'+c] for c in 'XYZ'],-1);nx=N@R;ny=N@U
    h,w=oid.shape;S=S or (w/3840 if not transparent else w/div)
    px=lambda v:float(v*S)
    lum=rgb.mean(-1)/np.maximum(A,.05);ref=ref or np.percentile(lum[mid>0],88);print('ref',ref);t=np.clip(lum/ref,0,1.15)
    kinds=np.array(['']+[m[1] for m in mt[1:]]);cols=[m[0] if m else '' for m in mt]
    K=lambda *k:np.isin(mid,[i for i,m in enumerate(mt) if m and m[1] in k]);CN=lambda *c:np.isin(mid,[i for i,m in enumerate(mt) if m and m[0] in c])
    SK_={'#FFD3B0':'#FBD9BE','#EDB48A':'#F0C3A0','#C68657':'#CE9A72','#8E5B3C':'#A37553','#FBC9A8':'#F9D0B4','#5B3420':'#7A4E35','#2A1B14':'#4A3A34','#1D1715':'#453B3A','#8C4A24':'#A8663D','#D99A3C':'#E3AE5C'}
    table=np.stack([hx(PAL.get(c,SK_.get(c,c))) if c else np.ones(3,np.float32) for c in cols])
    # hand wobble: colour and line are displaced differently, so they never register perfectly
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    wob=lambda a,s:(xx+fbm(h,w,px(s),rng,2)*px(a),yy+fbm(h,w,px(s),rng,2)*px(a))
    mx,my=wob(2.6,90);wm=lambda a,i=cv2.INTER_NEAREST:cv2.remap(a.astype(np.float32),mx.astype(np.float32),my.astype(np.float32),i,borderMode=cv2.BORDER_REPLICATE)
    midw=np.rint(wm(mid)).astype(int);oidw=np.rint(wm(oid)).astype(np.int32);tw=wm(cv2.GaussianBlur(t,(0,0),px(5)),cv2.INTER_LINEAR);nxw=wm(cv2.GaussianBlur(nx,(0,0),px(4)),cv2.INTER_LINEAR);nyw=wm(cv2.GaussianBlur(ny,(0,0),px(4)),cv2.INTER_LINEAR)
    zw=wm(z);inside=midw>0
    # paper
    pap=.6*fbm(h,w,px(3.2),rng,2)+.4*fbm(h,w,px(9),rng,3);pap/=pap.std()
    paper=np.ones((h,w,3),np.float32)*np.array([.992,.978,.948],np.float32)
    # ---- wash
    blush0=[i for i,m in enumerate(mt) if m==['pink','felt']];lab0,_=ndi.label(np.isin(midw,blush0));sz=np.bincount(lab0.ravel());bl0=(lab0>0)&(sz[lab0]<px(90)**2)
    skins=[i for i,c in enumerate(cols) if c in SK_ and c in('#FFD3B0','#EDB48A','#C68657','#8E5B3C','#FBC9A8')]
    if bl0.any():
        ix=ndi.distance_transform_edt(~np.isin(midw,skins),return_distances=False,return_indices=True);midw=np.where(bl0,midw[tuple(ix)],midw);oidw=np.where(bl0,oidw[tuple(ix)],oidw)
    bl1=np.isin(mid,blush0);lab1,_=ndi.label(bl1);sz=np.bincount(lab1.ravel());bl1&=(sz[lab1]<px(90)**2)
    if bl1.any():ix=ndi.distance_transform_edt(~np.isin(mid,skins),return_distances=False,return_indices=True);oid=np.where(bl1,oid[tuple(ix)],oid);mid=np.where(bl1,mid[tuple(ix)],mid)
    C=table[midw]
    e=(oidw!=np.roll(oidw,1,0))|(oidw!=np.roll(oidw,1,1));dist=cv2.distanceTransform((~e).astype(np.uint8),cv2.DIST_L2,5)
    n1=fbm(h,w,px(150),rng,5);n2=fbm(h,w,px(36),rng,3)
    s1=ss(.05,-.05,tw-.74+.045*n2+.03*n1);s2=ss(.05,-.05,tw-.44+.04*n2)
    skin0=np.isin(midw,[i for i,c in enumerate(cols) if c in('#FFD3B0','#EDB48A','#C68657','#8E5B3C','#FBC9A8')]);dens=1+.16*n1+.05*n2+.42*s1+.5*s2
    far=np.clip((zw-19)/16,0,1)*(inside)
    dens*=1-.45*far
    edge=np.exp(-dist/px(4.5))*.26+np.exp(-dist/px(16))*.10;dens+=edge*(1-far*.6)
    dens+=.05*pap;dens=np.where(skin0,.55+.45*dens,dens)
    lit=ss(.93,1.08,tw+.02*n2)*(~np.isin(midw,[i for i,k in enumerate(kinds) if k=='glow']));dens*=1-.38*lit
    absb=-np.log(np.clip(C,.03,.985));col=np.exp(-absb*dens[...,None])
    cool=np.array([.80,.84,.97],np.float32);sh=(.30*s1+.32*s2)[...,None];col*=1-sh*(1-np.where(skin0[...,None],np.array([.97,.84,.80],np.float32),cool))*1.5
    # white slivers where the brush did not reach the line
    gap=ss(.9,1.35,fbm(h,w,px(60),rng,2))*ss(px(6),px(2),dist)*inside*(far<.3)*(~skin0);col=col*(1-.75*gap[...,None])+paper*.75*gap[...,None]
    # ---- sky
    yv=np.linspace(0,1,h,dtype=np.float32)[:,None]
    if not transparent:
        g=np.clip(1-yv/.62,0,1);bl=hx('#9FD0E4') if not night else hx('#31457F');wm_=hx('#FDEBD3') if not night else hx('#7C7FB2')
        big=fbm(h,w,px(420),rng,6);st=cv2.resize(fbm(h//2,w//10,px(20),rng,4),(w,h),interpolation=cv2.INTER_CUBIC)
        d=np.clip(g**1.25*.92+(.075*big+.035*st+.02*n2)*(.35+g),0,1.4)
        lev=np.abs(((d*2.3+.05*big)%1)-.5);bloom=ss(.05,.0,lev)*.045*g
        a=-np.log(bl)*(d+bloom+.02*pap)[...,None]-np.log(wm_)*np.clip(.9-g+.1*big,0,1)[...,None]
        sky=paper*np.exp(-a)
        if night:sky*=np.exp(-(-np.log(hx('#3C4C86')))*.55)
        base=np.where(inside[...,None],paper*col,sky)
    else:base=np.where(inside[...,None],paper*col,paper)
    # clouds are left almost as bare paper
    big_ids=None
    # ---- coloured pencil that follows the form
    nn=np.hypot(nxw,nyw);dx=np.cos(np.radians(-58));dy=np.sin(np.radians(-58))
    tx=nyw/np.maximum(nn,1e-3);ty=nxw/np.maximum(nn,1e-3)
    sgn=np.where(tx*dx+ty*dy<0,-1,1);tx*=sgn;ty*=sgn
    form=np.isin(kinds[midw],['clay','bean','felt','cloth','crown'])*ss(.15,.6,nn)*.75
    isg=np.isin(midw,[i for i,c in enumerate(cols) if c in('grass','grass2','mint')]);form=np.where(isg,0,form)
    vx=(dx*(1-form)+tx*form).astype(np.float32);vy=(dy*(1-form)+ty*form).astype(np.float32)
    # wood grain runs along each board
    wid=[i for i,m in enumerate(mt) if m and m[1]=='wood'];wood=np.isin(midw,wid)
    slices=ndi.find_objects(oidw)
    for i in np.unique(oidw[wood]):
        sl=slices[i-1];m=(oidw[sl]==i)
        if m.sum()<60:continue
        y,x=np.nonzero(m);y=y[::max(1,len(y)//400)];x=x[::max(1,len(x)//400)];c=np.cov(np.stack([x,y]).astype(float));ev,ec=np.linalg.eigh(c);v=ec[:,1]
        if ev[1]<ev[0]*1.6:continue
        vx[sl][m]=v[0];vy[sl][m]=v[1]
    l=np.hypot(vx,vy)+1e-6;vx=(vx/l).astype(np.float32);vy=(vy/l).astype(np.float32)
    ns=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),px(1.5));pen=lic(vx,vy,ns,int(px(26)));pen+=.35*pap
    ns=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),px(1.5));c,s=.80,.6
    pen2=lic((vx*c-vy*s).astype(np.float32),(vx*s+vy*c).astype(np.float32),ns,int(px(20)))+.35*pap
    skin=np.isin(midw,[i for i,c in enumerate(cols) if c in('#FFD3B0','#EDB48A','#C68657','#8E5B3C','#FBC9A8')]);hair=np.isin(midw,[i for i,c in enumerate(cols) if c in('#5B3420','#2A1B14','#D99A3C','#8C4A24','#1D1715')])
    lum_=0;cov=.26+1.25*np.clip(1-tw,0,1)+.12*n1-.30*lit+.25*wood+.45*hair-.30*skin-.45*isg-.35*far
    m1=ss(.35,1.25,pen-1.9+2.0*np.clip(cov,0,1.1))*inside
    m1*=1-.8*isg*ss(.1,.3,far)
    dark=np.clip(C**1.75*np.array([.84,.80,.88],np.float32),0,1)
    base=base*(1-(m1*.52)[...,None])+dark*(m1*.52)[...,None]
    m2=ss(.5,1.3,pen2-1.2+1.3*np.clip(.85-tw,0,1))*inside*(1-far*.7);base*=1-(m2*.30)[...,None]*(1-np.array([.62,.60,.78],np.float32))
    lt=ss(1.0,1.7,pen2+1.0*lit-.25)*inside*(.30+.4*hair)*(1-far);base=base*(1-(lt*.5)[...,None])+(1-(1-C)*.45)*(lt*.5)[...,None]
    if not transparent:
        kx=np.full((h,w),np.cos(-.18),np.float32);ky=np.full((h,w),np.sin(-.18),np.float32)
        sp=lic(kx,ky,cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),px(1.7)),int(px(34)))+.4*pap
        m=ss(.8,1.7,sp-.75+.6*g+.2*big)*(~inside);base=base*(1-(m*.13)[...,None])+hx('#5E9CBC' if not night else '#1E2F66')*(m*.13)[...,None]
    # ---- drawn details
    ov=2;lay=lambda:np.zeros((h,w),np.uint8)
    def ribbon(L,p,wd,a=255):
        p=np.asarray(p,np.float32)
        if len(p)<2:return
        d=np.gradient(p,axis=0);q=np.stack([-d[:,1],d[:,0]],1);q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-6;wd=np.broadcast_to(wd,len(p))[:,None]/2
        a_=p+q*wd;b_=p-q*wd
        for i in range(len(p)-1):cv2.fillConvexPoly(L,np.round(np.stack([a_[i],a_[i+1],b_[i+1],b_[i]])*16).astype(np.int32),int(a),cv2.LINE_AA,4)
    grain=ss(-1.5,.5,pap)*.55+.45
    def blend(L,c,op=1.):
        nonlocal base
        a=(L.astype(np.float32)/255*op*grain)[...,None];base=base*(1-a)+(c if not isinstance(c,str) else hx(c))*a
    # grass: thousands of pencil blades, smaller with distance
    if isg.any() and not transparent:
        Ls=[lay() for _ in range(4)];gy,gx=np.nonzero(isg[::4,::4]);gy*=4;gx*=4;zz=zw[gy,gx];pass
        r2=np.random.default_rng(5);N_=26000;qx=r2.integers(0,w,N_);qy=(h*(.5+.5*r2.random(N_))).astype(int);acc=r2.random(N_);r_=r2.uniform(.7,1.7,N_);b_=r2.normal(0,.35,N_);q_=r2.integers(0,4,N_);a_=r2.integers(120,230,N_);zz=zw[qy,qx];pr=.55*(zz/14)**2*np.clip(1.15+n1[qy,qx]*.45,.2,2)
        for k in np.nonzero(isg[qy,qx]&(zz<21)&(acc<pr))[0]:
            x,y,d=qx[k],qy[k],zz[k];s=px(300)/d*r_[k];b=b_[k]
            u=np.linspace(0,1,6);p=np.stack([x+s*b*u**1.7,y-s*u*(1-.15*abs(b))],1);ribbon(Ls[q_[k]],p,np.maximum(.9*S,px(55)/d*(1-u)**.7),a_[k])
        for L,c in zip(Ls,('#5F8748','#86A650','#3F6B45','#D5DB8E')):
            L[~isg]=0;blend(L,c if not night else hx(c)*.5,.75)
    # foliage: loose leaf scribbles on every tree crown
    tree=J.get('x');crown=K('crown')
    if crown.any() and not transparent:
        Ls=[lay() for _ in range(3)];gy,gx=np.nonzero(crown[::3,::3]);gy*=3;gx*=3
        r2=np.random.default_rng(6);N_=int(.0034*w*h/S**2);qx=r2.integers(0,w,N_);qy=r2.integers(0,h,N_);r_=r2.uniform(7,15,N_);an_=r2.uniform(-2.6,-.5,N_);tn=r2.normal(0,.12,N_);al=r2.integers(120,235,N_)
        for k in np.nonzero(crown[qy,qx])[0]:
            x,y=qx[k],qy[k];r=px(r_[k]);an=an_[k];u=np.linspace(0,1,7);bow=np.sin(u*np.pi)*r*.42
            ax,ay=np.cos(an),np.sin(an);p=np.stack([x+ax*u*r*1.7-ay*bow,y+ay*u*r*1.7+ax*bow],1);p2=np.stack([x+ax*u*r*1.7+ay*bow,y+ay*u*r*1.7-ax*bow],1)
            tt=t[y,x]+tn[k];L=Ls[0 if tt<.62 else 1 if tt<.88 else 2];cv2.fillPoly(L,[np.round(np.concatenate([p,p2[::-1]])*16).astype(np.int32)],int(al[k]),cv2.LINE_AA,4)
        for L,c in zip(Ls,('#39633F','#5F8C45','#D3DA84')):blend(L,c if not night else hx(c)*.55,.72)
    # speckles on the bean
    bn=K('bean')
    if bn.any():
        L=lay();r2=np.random.default_rng(7);gy,gx=np.nonzero(bn);x0,x1,y0,y1=gx.min(),gx.max(),gy.min(),gy.max();N_=210
        for fx,fy,r,e_,an,al in zip(r2.random(N_),r2.random(N_),np.abs(r2.normal(0,1,N_)),r2.uniform(.45,.8,N_),r2.uniform(-40,40,N_),r2.integers(90,220,N_)):
            r=(r*.027+.008)*(y1-y0);cv2.ellipse(L,(int((x0+fx*(x1-x0))*16),int((y0+fy*(y1-y0))*16)),(int(r*16),int(r*e_*16)),an,0,360,int(al),-1,cv2.LINE_AA,4)
        L[~bn]=0;blend(L,'#B4455B',.7)
    li=[i for i,m in enumerate(mt) if m and m[1]=='leaf'];L=lay()
    for i in np.unique(oidw[np.isin(midw,li)]):
        sl=slices[i-1];m=oidw[sl]==i;n=m.sum()
        if n<px(38)**2:continue
        y,x=np.nonzero(m);st=max(1,n//3000);y=y[::st].astype(float);x=x[::st].astype(float);cy,cx=y.mean(),x.mean();ev,ec=np.linalg.eigh(np.cov(np.stack([x,y])));v=ec[:,1];a_=(x-cx)*v[0]+(y-cy)*v[1];b_=-(x-cx)*v[1]+(y-cy)*v[0]
        bins=np.linspace(np.percentile(a_,1),np.percentile(a_,99),11);kk=np.digitize(a_,bins);mid_=[];wd_=[]
        for q in range(1,11):
            bb=b_[kk==q]
            if len(bb)<3:continue
            mid_.append(((bins[q-1]+bins[q])/2,bb.mean()));wd_.append((bb.max()-bb.min())/2)
        if len(mid_)<6:continue
        mid_=ndi.gaussian_filter1d(np.array(mid_),1,axis=0);W=lambda q:np.stack([cx+q[:,0]*v[0]-q[:,1]*v[1]+sl[1].start,cy+q[:,0]*v[1]+q[:,1]*v[0]+sl[0].start],1)
        ribbon(L,W(mid_),px(3.2),215)
        dr=1 if wd_[1]>wd_[-2] else -1
        for q in range(1,len(mid_)-1):
            for sg in(-1,1):
                u=np.linspace(0,1,5)[:,None];e_=np.array([dr*wd_[q]*.55,sg*wd_[q]*.72]);ribbon(L,W(mid_[q]+u**1.15*e_+np.concatenate([0*u,-sg*np.sin(u*np.pi)*wd_[q]*.07],1)),px(2.0),165)
    L[~np.isin(midw,li)]=0;blend(L,'#E4EBB0' if not night else '#6E8A6A',.62)
    # printed clothes and bricks, drawn in each shape's own axes
    ci=[i for i,m in enumerate(mt) if m and m[1] in('cloth','brick')]
    for i in np.unique(oidw[np.isin(midw,ci)]):
        sl=slices[i-1];m=oidw[sl]==i;n=m.sum()
        if n<px(24)**2:continue
        y,x=np.nonzero(m);cy,cx=y.mean(),x.mean();co=np.cov(np.stack([x[::7],y[::7]]).astype(float));ev,ec=np.linalg.eigh(co);v=ec[:,1];wdt=np.sqrt(ev[0])*3.4
        Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]];jj=fbm(*m.shape,px(40),rng,2)*px(1.6);a_=(X-cx)*v[0]+(Y-cy)*v[1]+jj;b_=-(X-cx)*v[1]+(Y-cy)*v[0]+jj;q=int(midw[sl][m][0]);cn,kd=mt[q];a_=a_+.10*b_*b_/max(wdt,1)
        if kd=='brick':
            ph=px(15);rw=np.floor(Y/ph);k=np.maximum(ss(px(2.4),px(1),np.abs((Y+jj)%ph-ph/2)),ss(px(2.4),px(1),np.abs((X+jj+(rw%2)*px(13))%px(26)-px(13))));c2=hx('#F6E3CC');op=.8
        elif cn in('blue','coral','sun'):
            ph=max(wdt*.30,px(7));k=ss(ph*.17,ph*.08,np.abs(a_%ph-ph/2));c2=hx({'blue':'#F4F1E2','coral':'#FBE3C4','sun':'#FFF3CF'}[cn]);op=.85
        elif cn in('pink','mint'):
            ph=max(wdt*.30,px(8));rw=np.floor(a_/ph);bb=(b_+(rw%2)*ph/2)%ph-ph/2;aa=a_%ph-ph/2;k=ss(ph*.24,ph*.15,np.hypot(aa,bb));c2=hx({'pink':'#FFF0E6','mint':'#FFFBEA'}[cn]);op=.9
        else:continue
        k=(k*m*op*np.clip(.55+.45*grain[sl],0,1))[...,None];sub=base[sl];base[sl]=sub*(1-k)+c2*(.72+.28*np.clip(tw[sl],0,1))[...,None]*k
    # ---- pencil line
    line=lay();soft=lay();depthmin=z
    ids=np.unique(oid);ids=ids[ids>0];sl_=ndi.find_objects(oid);pad=3
    j1=fbm(h,w,px(70),rng,3);j2=fbm(h,w,px(70),rng,3);j3=fbm(h,w,px(160),rng,3);j4=fbm(h,w,px(160),rng,3)
    blush=[i for i,m in enumerate(mt) if m==['pink','felt']];tiny=set(i for i,c in enumerate(cols) if c in('ink','#9C3F3A') or (c=='white' and kinds[i]=='glow'));gs=set(i for i,c in enumerate(cols) if c in('grass','grass2','mint'))
    for i in ids:
        sl=sl_[i-1];y0,y1,x0,x1=max(0,sl[0].start-pad),min(h,sl[0].stop+pad),max(0,sl[1].start-pad),min(w,sl[1].stop+pad)
        m=(oid[y0:y1,x0:x1]==i).astype(np.uint8);n=int(m.sum())
        if n<px(30)*px(3):continue
        yy0,xx0=np.nonzero(m);mi=mid[y0+yy0[n//2],x0+xx0[n//2]]
        if mi in tiny or (mi in blush and n<px(90)**2):continue
        rng=np.random.default_rng([seed,int((x0+x1)/px(12)),int((y0+y1)/px(12)),n//max(1,int(px(40)**2))]);zmed=float(np.median(z[y0:y1,x0:x1][m>0]));f=np.clip(15.5/zmed,.25,1.6) if not transparent else 1.
        bw=px(5.2)*f*np.clip((n/px(120)**2)**.12,.55,1.15)*(.7 if mi in gs else 1)
        cs,_=cv2.findContours(cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        for c in cs:
            c=c[:,0,:].astype(np.float32)-1+[x0,y0]
            if len(c)<px(22):continue
            c=ndi.gaussian_filter1d(c,px(3.2),axis=0,mode='wrap');step=max(2,int(px(5)));c=c[::step]
            if len(c)<5:continue
            tg=np.roll(c,-1,0)-np.roll(c,1,0);no=np.stack([tg[:,1],-tg[:,0]],1);no/=np.linalg.norm(no,axis=1,keepdims=True)+1e-6
            def at(a,p):return a[np.clip(np.rint(p[:,1]),0,h-1).astype(int),np.clip(np.rint(p[:,0]),0,w-1).astype(int)]
            q1=c+no*px(6);q2=c-no*px(6);own=at(oid,q1)==i;ouq=np.where(own[:,None],q2,q1)
            zo=at(z,ouq);zi=at(z,c);ok=(zo>=zi-.02*zmed/15)&(at(oid,ouq)!=i)&(c[:,0]>3)&(c[:,1]>3)&(c[:,0]<w-4)&(c[:,1]<h-4)
            if not ok.any():continue
            if ok.all():runs=[np.arange(len(c)+3)%len(c)]
            else:
                st=int(np.argmin(ok));o2=np.roll(ok,-st);lab,k=ndi.label(o2);runs=[(np.nonzero(lab==r)[0]+st)%len(c) for r in range(1,k+1)]
            for r in runs:
                if len(r)<3:continue
                p=c[r];k0=0
                while k0<len(p)-2:
                    ln=int(rng.uniform(26,75));q=p[max(0,k0-2):k0+ln].copy();k0+=ln
                    if len(q)<3:break
                    u=np.linspace(0,1,len(q));d=np.stack([at(j1,q),at(j2,q)],1)*px(1.7)*f;q2_=q+d+rng.normal(0,px(.6),2)
                    pr=.72+.28*np.clip(at(j3,q),-1.4,1.4);lt_=at(t,q);wd=bw*pr*(1.25-.5*np.clip(lt_,0,1))*np.clip(np.minimum(u,1-u)*7+.28,0,1)
                    ribbon(line,q2_,np.maximum(wd,px(1.3)),225)
                    if rng.random()<.42 and len(q)>7:
                        a,b=sorted(rng.integers(0,len(q),2));
                        if b-a>4:
                            q3=q[a:b]+np.stack([at(j3,q[a:b]),at(j4,q[a:b])],1)*px(3.4)*f;ribbon(soft,q3,px(1.9)*f,170)
    # small face marks are drawn solid
    if bl0.any():
        k=cv2.GaussianBlur(bl0.astype(np.float32),(0,0),px(4))*(.45+.4*ss(-.5,1,pen))*skin0;base=base*(1-(k*.62)[...,None])+hx('#E8787A')*(k*.62)[...,None]
    face=np.isin(mid,list(tiny-{i for i,c in enumerate(cols) if c=='white'}));fm=cv2.GaussianBlur(face.astype(np.float32),(0,0),px(1.2));fc=table[mid]
    lx,ly=wob(1.1,50);line=cv2.remap(line,lx.astype(np.float32),ly.astype(np.float32),cv2.INTER_LINEAR)
    ink=np.clip(cv2.GaussianBlur(table[mid],(0,0),px(5))**1.6*.42*np.array([1.05,.85,.80],np.float32)+np.array([.05,.03,.04],np.float32),0,1)
    farl=np.clip((cv2.erode(z.astype(np.float32),np.ones((5,5)))-18)/18,0,.6)
    a=(line.astype(np.float32)/255*(.62+.38*grain)*(1-farl)*.95)[...,None];base=base*(1-a)+ink*a
    a=(soft.astype(np.float32)/255*grain*.6*(1-farl))[...,None];base=base*(1-a)+ink*a
    a=(fm*.96)[...,None];base=base*(1-a)+np.where(face[...,None],fc*.8,hx('#33241F'))*a
    # paper tooth over everything
    if transparent:
        ia=cv2.GaussianBlur(inside.astype(np.float32),(0,0),.8);la=np.maximum(line.astype(np.float32)/255*(.62+.38*grain)*.95,soft.astype(np.float32)/255*grain*.6)
        if lines:
            hk=ss(.55,1.4,pen2-1.2+1.3*np.clip(.85-tw,0,1))*inside*.28;L_=np.maximum(la,hk)*.92
            q=cv2.resize(L_.astype(np.float32),(round(w*final),round(h*final)),interpolation=cv2.INTER_AREA);z_=np.zeros(q.shape+(4,),np.uint8);z_[...,:3]=(56,66,84);z_[...,3]=(q*255).astype(np.uint8);cv2.imwrite(lines,z_)
            if only_lines:return
        sa=np.clip(np.where(oid==0,A,0),0,1);sa=cv2.GaussianBlur(sa.astype(np.float32),(0,0),px(5));m=ss(.10,.5,sa+.03*n2);ex=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy])/(.05*w)
        k2=lic(np.full((h,w),.94,np.float32),np.full((h,w),-.34,np.float32),cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),px(1.7)),int(px(40)))+.4*pap
        sh_=m*(.13+.34*ss(.1,1.1,k2))*np.clip(ex,0,1)
        rgb_=np.where(inside[...,None],base,ink);oa=np.maximum(la,0);al_=oa+sh_*(1-oa);rgb_o=(ink*oa[...,None]+hx('#4B4A60')*(sh_*(1-oa))[...,None])/np.maximum(al_,1e-4)[...,None]
        al=ia+al_*(1-ia);pm=(base*(1+.02*pap[...,None]))*ia[...,None]+rgb_o*(al_*(1-ia))[...,None]
        big_=np.dstack([pm,al]).astype(np.float32);o=cv2.resize(big_,(round(w*final),round(h*final)),interpolation=cv2.INTER_AREA);al=o[...,3:];o[...,:3]=o[...,:3]/np.maximum(al,1e-4)
        o=(np.clip(o[...,[2,1,0,3]],0,1)*255).astype(np.uint8);cv2.imwrite(out or D+name+'_art.png',o);return o
    base*=1+.020*pap[...,None];base=np.clip(base,0,1)
    if night:
        gl=np.isin(mid,[i for i,k in enumerate(kinds) if k=='glow']).astype(np.float32);small=lambda a,s:cv2.resize(cv2.GaussianBlur(cv2.resize(a,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),px(s)/4),(w,h))
        lm=small(np.where(inside,np.clip(lum,0,3),0).astype(np.float32),14);q=lm/np.percentile(lm[inside],50);lmk=np.clip(ss(1.35,3.2,q)+0,0,1);lmk=np.maximum(lmk,gl)[...,None]
        tint=np.array([.36,.43,.70],np.float32)*(1-lmk)+np.array([1.0,.93,.80],np.float32)*lmk
        base=np.where(inside[...,None],base*tint,base*np.array([1.05,1.08,1.12],np.float32)+np.array([.16,.13,.17],np.float32)*(yv/.6)[...,None].clip(0,1)**2)
        halo=(small(gl,18)*.75+small(gl,60)*.9)[...,None];base=1-(1-np.clip(base,0,1))*(1-np.clip(halo*np.array([1.,.78,.42],np.float32),0,.85)*(1-gl[...,None]))
    o=cv2.resize((base[...,::-1]*255),(round(w*final),round(h*final)),interpolation=cv2.INTER_AREA);o=np.clip(o,0,255).astype(np.uint8)
    cv2.imwrite(out or D+name+'_art.png',o);return o
DIV=dict(talk=2000,rooms=3000,grow=2000,move=1500,book=1300,feel=1200,self=1200,make=1450,find=1200,set0=2100,set1=2100,set2=2100,set3=2100,team0=1150,team1=1150,team2=1150)
if __name__=='__main__':
    for n in sys.argv[1:]:
        b=n.split('_')[-1]
        if b in DIV:paint(n,transparent=True,div=DIV[b])
        else:paint(n,night='night' in n)
