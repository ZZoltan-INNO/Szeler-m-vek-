from paint import *
O='../kepek/'
from PIL import Image
def wash(name,W,H,c,seed,edge=1.,q=80):
    rng=np.random.default_rng(seed);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);m=20;r=46
    X=xx+fbm(H,W,170,rng,4)*5;Y=yy+fbm(H,W,170,rng,4)*5;X+=fbm(H,W,14,rng,3)*1.1;Y+=fbm(H,W,14,rng,3)*1.1
    dx=np.abs(X-W/2)-(W/2-m-r);dy=np.abs(Y-H/2)-(H/2-m-r);d=-(np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-r)
    n1=fbm(H,W,320,rng,6);pap=.6*fbm(H,W,2.2,rng,2)+.4*fbm(H,W,7,rng,3)
    lev=np.abs(((n1*.9+3)%1)-.5);dens=.92+.13*n1+.05*pap+(np.exp(-np.clip(d,0,None)/3.2)*.42+np.exp(-np.clip(d,0,None)/20)*.12)*edge+ss(.05,0,lev)*.07
    C=np.exp(np.log(np.clip(hx(c),.02,.99))*dens[...,None]);a=ss(-.8,.8,d)*(1-.10*ss(1.4,2.4,pap))
    im=(np.dstack([np.clip(C,0,1),a])*255).astype(np.uint8);Image.fromarray(im,'RGBA').save(O+name+'.webp',quality=q,method=6);print(name,W,H)
for i,c in enumerate(('#F9CBCB','#C3DFEA','#FBE2A0','#CFE3B4','#F9D3B4','#DAD0EC')):wash('folt%d'%i,760,1120,c,40+i)
wash('foltnagy',1500,620,'#F7CE6B',9);wash('foltnap',1500,860,'#CFE6EE',12)
for i,c in enumerate(('#CFE3B4','#C3DFEA','#FBE2A0')):wash('iv%d'%i,700,820,c,60+i)
# paper grain: a repeating, almost invisible tile
rng=np.random.default_rng(3);n=512
def tile(s):
    g=rng.standard_normal((n,n));f=np.fft.fft2(g);k=np.hypot(*np.meshgrid(np.fft.fftfreq(n),np.fft.fftfreq(n)));f*=np.exp(-(k*s)**2*20);x=np.fft.ifft2(f).real;return x/x.std()
g=.6*tile(1.0)+.4*tile(3.);g/=g.std();im=np.zeros((n,n,4),np.uint8);im[...,:3]=np.where(g[...,None]>0,255,(70,52,30));im[...,3]=np.clip(np.abs(g)*7,0,34)
Image.fromarray(im,'RGBA').save(O+'papir.webp',quality=60,method=6)
