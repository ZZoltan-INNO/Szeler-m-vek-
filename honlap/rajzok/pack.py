import cv2,numpy as np,json
from PIL import Image
from order import *
M=json.load(open('cut/meta.json'));K='../kepek/';Q=1.25
bg0=cv2.imread('cut/bg0.png');bg1=cv2.imread('cut/bg1.png')
cv2.setNumThreads(4)
Image.fromarray(bg0[...,::-1]).save(K+'kert.webp',quality=84,method=6)
S={}
def add(n,rgba,x,y,w,h):# x,y,w,h in 1920 space
    a=rgba[...,3];ys=np.where(a.max(1)>3)[0];xs=np.where(a.max(0)>3)[0]
    if not len(ys):return
    f=rgba.shape[1]/w;y0,y1,x0,x1=max(0,ys[0]-2),ys[-1]+3,max(0,xs[0]-2),xs[-1]+3;S[n]=(rgba[y0:y1,x0:x1],x+x0/f,y+y0/f,f)
names=ORDER+[k for k in B if k not in ORDER and k[:2]!='bg']
for n in names:
    o=cv2.imread('cut/'+n+'.png',-1).astype(np.float32);b=B[n];w,h=b[2]-b[0],b[3]-b[1];a=o[...,3:]/255
    q=cv2.resize(np.dstack([o[...,:3]*a,a]),(round(w*Q),round(h*Q)),interpolation=cv2.INTER_AREA);al=np.maximum(q[...,3:],1e-4);r=np.dstack([np.clip(q[...,:3]/al,0,255),q[...,3:]*255]).astype(np.uint8);add(n,r,b[0],b[1],w,h)
d=np.abs(bg1.astype(np.float32)-bg0).mean(-1);d=cv2.GaussianBlur(d,(0,0),6);m=np.clip((d-1.5)/3,0,1);m=cv2.GaussianBlur(m,(0,0),5)
e=np.dstack([bg1.astype(np.float32),m*255]).astype(np.uint8);e=cv2.resize(e,(2400*4//5,1350*4//5),interpolation=cv2.INTER_AREA);add('arnyek',e,0,0,1920,1080)
W=2560;x=y=rowh=0;pos={}
for n in sorted(S,key=lambda n:-S[n][0].shape[0]):
    im=S[n][0];h,w=im.shape[:2]
    if x+w>W:x=0;y+=rowh+4;rowh=0
    pos[n]=(x,y);x+=w+4;rowh=max(rowh,h)
H=y+rowh;A=np.zeros((H,W,4),np.uint8);J={}
for n,(ax,ay) in pos.items():
    im,X,Y,f=S[n];h,w=im.shape[:2];A[ay:ay+h,ax:ax+w]=im;J[n]=[ax,ay,w,h,round(X,1),round(Y,1),round(w/f,1),round(h/f,1)]
Image.fromarray(A[...,[2,1,0,3]],'RGBA').save(K+'figurak.webp',quality=88,method=6,exact=False)
def pack(S,W):
    x=y=rowh=0;pos={}
    for n in sorted(S,key=lambda n:-S[n][0].shape[0]):
        h,w=S[n][0].shape[:2]
        if x+w>W:x=0;y+=rowh+4;rowh=0
        pos[n]=(x,y);x+=w+4;rowh=max(rowh,h)
    A=np.zeros((y+rowh,W,4),np.uint8);J={}
    for n,(ax,ay) in pos.items():
        im,X,Y,f=S[n];h,w=im.shape[:2];A[ay:ay+h,ax:ax+w]=im;J[n]=[ax,ay,w,h,round(X,1),round(Y,1),round(w/f,1),round(h/f,1)]
    return A,J
S={}
for n in ORDER:
    o=cv2.imread('cut/'+n+'_l.png',-1)
    if o is None:continue
    b=B[n];w,h=b[2]-b[0],b[3]-b[1];o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA);o[...,:3]=(56,66,84);add(n,o,b[0],b[1],w,h)
A2,J2=pack(S,1600);Image.fromarray(A2[...,[2,1,0,3]],'RGBA').save(K+'vazlat.webp',quality=70,method=6);print('vazlat',A2.shape)
P={k:([[round(c) for c in v] for v in p] if k=='ut' else [round(p[0],1),round(p[1],1)]) for k,p in M['piv'].items() if not k.endswith('_eye')}
json.dump(dict(s=J,l=J2,p=P),open('sprites.json','w'),separators=(',',':'));import os;print(A.shape,os.path.getsize(K+'figurak.webp')//1024,os.path.getsize(K+'kert.webp')//1024,os.path.getsize('sprites.json'))
