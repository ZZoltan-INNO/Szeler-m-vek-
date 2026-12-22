/* hero: cut-out film. Every figure is one finished drawing; only whole drawings move, so lines never flicker. */
const root=document.documentElement,world=$('world'),still=$('still'),playBtn=$('playBtn');
const pIc=p=>p?'<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M5 3l10 6-10 6z" fill="currentColor"/></svg>':'<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 3h3.500v12H4zM10.500 3H14v12h-3.500z" fill="currentColor"/></svg>';
let paused=false,onScreen=true;
const setBtn=()=>{playBtn.innerHTML=pIc(paused);playBtn.setAttribute('aria-label',paused?'Animáció indítása':'Animáció megállítása')};
(()=>{
const FILM=/*DATA*/null/*END*/;
const R=FILM.s,Z=FILM.l,V=FILM.p,cv=document.createElement('canvas'),c=cv.getContext('2d');if(!c)return;
cv.setAttribute('aria-hidden','true');
const {sin,cos,PI,min,max,abs,floor}=Math,cl=x=>min(1,max(0,x)),deg=PI/180,sm=x=>{x=cl(x);return x*x*(3-2*x)};
const pulse=(t,T,a,b,e)=>{t=((t%T)+T)%T;return sm((t-a)/e)*(1-sm((t-b)/e))};
let atlas=new Image(),sketch=new Image(),W=0,H=0,k=1,ox=0,oy=0,clock=0,last=0,raf=0,m=1,calm=false;
/* growing: one unhurried movement. The pencil line runs ahead, the watercolour follows it. */
const START=.35,STEM=6;
const ease=x=>{x=cl(x);return 1-(1-x)*(1-x)*(1-x)};
/* a wet, uneven blot: the edge of the paint as it spreads over the paper */
const blot=(()=>{const n=384,b=document.createElement('canvas');b.width=b.height=n;const x=b.getContext('2d'),d=x.createImageData(n,n),G=[];for(let i=0;i<4096;i++){const q=sin(i*127.1+311.7)*43758.5453;G.push(q-floor(q))}
  const N=(u,v)=>{const i=floor(u),j=floor(v),f=u-i,g=v-j,a=f*f*(3-2*f),e=g*g*(3-2*g),h=(p,q)=>G[((p&63)+(q&63)*64)];return (h(i,j)*(1-a)+h(i+1,j)*a)*(1-e)+(h(i,j+1)*(1-a)+h(i+1,j+1)*a)*e};
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/n*2-1,v=j/n*2-1,q=Math.hypot(u,v)+.26*(N(i/42,j/42)-.5)+.13*(N(i/15+9,j/15)-.5)+.06*(N(i/5,j/5+7)-.5);d.data[(j*n+i)*4+3]=255*sm((.80-q)/.10)}
  x.putImageData(d,0,0);return b})();
const oc=document.createElement('canvas'),o=oc.getContext('2d');
/* one drawing, visible only where the mask has already reached */
const masked=(img,q,mask)=>{const w=q[2],h=q[3];if(oc.width<w)oc.width=w;if(oc.height<h)oc.height=h;o.setTransform(1,0,0,1,0,0);o.globalCompositeOperation='source-over';o.clearRect(0,0,w+1,h+1);o.save();o.beginPath();o.rect(0,0,w,h);o.clip();o.drawImage(img,q[0],q[1],w,h,0,0,w,h);o.globalCompositeOperation='destination-in';o.setTransform(w/q[6],0,0,h/q[7],-q[4]*w/q[6],-q[5]*h/q[7]);mask();o.restore();c.drawImage(oc,0,0,w,h,q[4],q[5],q[6],q[7])};
const reach=(q,x,y)=>max(Math.hypot(q[4]-x,q[5]-y),Math.hypot(q[4]+q[6]-x,q[5]-y),Math.hypot(q[4]-x,q[5]+q[7]-y),Math.hypot(q[4]+q[6]-x,q[5]+q[7]-y));
const spread=(x,y,R)=>()=>o.drawImage(blot,x-R,y-R,2*R,2*R);
/* sketch a, paint b (0..1), spreading from x,y; far = distance to cover */
const paint=(n,a,b,x,y,far)=>{const q=R[n],l=Z[n];if(a<=0||!q)return;if(b>=1){put(n);return}const F=(far||reach(q,x,y))*1.62;
  if(l){if(a>=1)c.drawImage(sketch,l[0],l[1],l[2],l[3],l[4],l[5],l[6],l[7]);else masked(sketch,l,spread(x,y,F*a))}
  if(b>0)masked(atlas,q,spread(x,y,F*b))};
const put=(n,al)=>{const q=R[n];if(!q)return;if(al!==undefined)c.globalAlpha*=al;c.drawImage(atlas,q[0],q[1],q[2],q[3],q[4],q[5],q[6],q[7]);if(al!==undefined)c.globalAlpha=1};
/* run f with the paper turned (degrees), scaled and shifted around a pivot */
const at=(p,o,f)=>{const v=typeof p==='string'?V[p]||[R[p][4]+R[p][6]/2,R[p][5]+R[p][7]/2]:p;c.save();c.translate(v[0]+(o.x||0),v[1]+(o.y||0));if(o.r)c.rotate(o.r*deg);if(o.s!==undefined||o.w!==undefined)c.scale((o.s??1)*(o.w??1),o.s??1);if(o.h)c.scale(1,o.h);c.translate(-v[0],-v[1]);f();c.restore()};
const along=u=>{const P=V.ut,x=cl(u)*(P.length-1),i=min(P.length-2,floor(x)),f=x-i;return [P[i][0]+(P[i+1][0]-P[i][0])*f,P[i][1]+(P[i+1][1]-P[i][1])*f]};
const head=(n,t,off,r,extra)=>at(n+'_head',{r,...extra},()=>put(n+(m&&((t+off)%4.3<.13||(t+off)%11.7<.12)?'_headb':'_head')));
function draw(t){
  const tt=t-START,T=cl(tt/STEM),Te=T<1?T*(.42+T*(1.22-.64*T)):1,w=(p,f=0)=>m*sin(t*2*PI/p+f);
  c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);c.setTransform(k,0,0,k,ox,oy);
  if(tt>0)put('arnyek',sm((tt-1.500)/6));
  [[0,16,71,0],[1,-13,83,1],[2,20,59,2]].forEach(([i,a,p,f])=>at([0,0],{x:calm?0:a*w(p,f)},()=>put('felho'+i)));
  at('madar0',{r:-13*m*pulse(t,6.500,1,1.500,.18)-13*m*pulse(t,6.500,2.100,2.500,.18),y:-9*m*pulse(t,9,5,5.120,.14)},()=>put('madar0'));
  at('madar1',{r:9*m*pulse(t,7.300,3,4.200,.25),y:-7*m*pulse(t,7.300,5.600,5.720,.14)},()=>put('madar1'));
  const fly=(n,dx,dy,p,f)=>{const a=t*2*PI/p+f,fl=.42+.58*abs(cos(t*(8+2*sin(a))+f));at(n,{x:m*dx*sin(a)+(n==='lepke0'?26:0),y:(n==='lepke0'?-125:0)+m*(dy*sin(2*a)+4*sin(t*3+f)),r:m*10*cos(a),w:m?fl:1},()=>put(n))};
  fly('lepke1',58,26,17,0);
  /* the shoot creeps along its winding path, thin at the tip and thicker the older it gets */
  const stalk=(img,q,u,wide)=>{const n=max(2,Math.ceil(u*60)),grown=u*760;masked(img,q,()=>{const A=[],B=[];let p,z,a=0;for(let i=0;i<=n;i++){const v=i/n*u,e=along(min(1,v+.01)),b=along(max(0,v-.01)),d=(u-v)*760;p=along(v);a=Math.atan2(e[1]-b[1],e[0]-b[0]);z=2.500+wide*(1-Math.exp(-d/(150+grown*.12)));A.push([p[0]-sin(a)*z,p[1]+cos(a)*z]);B.push([p[0]+sin(a)*z,p[1]-cos(a)*z])}o.beginPath();A.forEach(q=>o.lineTo(q[0],q[1]));o.arc(p[0],p[1],z,a+PI/2,a-PI/2,true);B.reverse().forEach(q=>o.lineTo(q[0],q[1]));o.closePath();o.fill()})};
  const full=T>=1?cl((tt-STEM)/1.600):0;
  if(tt>.1){if(full>=1)put('szar');else{stalk(sketch,Z.szar,min(1,Te+.035),46+50*full);stalk(atlas,R.szar,max(.002,Te-.03*(1-T)),40+60*full)}}
  /* the house: pencil first, then colour, from the platform upwards */
  const hA=cl((tt-5)/2.200),hB=cl((tt-6.300)/3),hx=V.haz[0],hy=V.haz[1]+20;
  const H_=n=>paint(n,hA*.5+hA*hA*.5,ease(hB)*.35+hB*.65,hx,hy,500);
  const sA=sm((tt-6.500)/1.300),sB=sm((tt-7.300)/1.700),hk=V.hinta_ko,late=n=>put(n,sm((tt-7.800)/1.200));
  if(sA>0)at('hinta_ko',{r:7.500*w(3.4)*sm((tt-7.500)/3)},()=>{paint('hinta_ko',sA,sB,hk[0],hk[1],360);if(sB>=1)at('hinta_body',{r:-2.500*w(3.4,-.5)*sm((tt-9)/2)},()=>{put('hinta_body');put('hinta_armL');put('hinta_armR');head('hinta',t,1.3,-5*w(3.4,-.7)*sm((tt-9)/2))});else['body','armL','armR','head'].forEach(k=>late('hinta_'+k))});
  /* leaves start folded against the stem, then slowly open while the paint runs into them */
  const inv=u=>{let a=0,b=1;for(let i=0;i<12;i++){const h=(a+b)/2;h*(.42+h*(1.22-.64*h))<u?a=h:b=h}return a*STEM};
  const grow=(n,u,d,sway,fold=0)=>{const e=(tt-inv(cl(u))-.25)/d;if(e<=0)return;const v=V[n];if(e>=1.200){at(n,{r:sway},()=>put(n));return}const root=along(u);const s=.06+.94*(1-Math.pow(1-cl(e),2.400)),op=sm(e);
    c.globalAlpha=sm(e*7);at(root,{s,r:fold*(1-op)*(1-op)},()=>at(n,{r:sway*op},()=>paint(n,1,sm((e-.12)/.95),v[0],v[1])));c.globalAlpha=1};
  const lv=i=>grow('level'+String(i).padStart(2,'0'),.075+i*.076,2.600,(1.5+i%3*.4)*w(5.2+i%4*.6,i*1.3),i%2?-52:52);
  lv(0);lv(1);grow('sziklevel',.012,2,2*w(5));
  put('bab0');if(tt>0)put('bab1',sm((tt-1.500)/6));
  for(let i=2;i<12;i++)lv(i);
  [.21,.39,.56,.71,.87].forEach((a,i)=>grow('inda'+i,a,2.800,2.500*w(4.600+i*.3,i),i%2?-60:60));
  [.40,.58,.74,.90].forEach((a,i)=>grow('huvely'+i,a,3.200,4*w(3.800+i*.35,i*2)));
  for(let i=0;i<6;i++)grow('virag'+i,.20+i*.145,3,1.800*w(4.400+i*.25,i*.9));
  if(tt>.1&&full<.5){const e=along(min(1,max(0,Te-.012))),v=V.csucs,f=along(min(1,Te+.05)),s=min(1,.25+T*2.200)*(1-sm(full*2))*.82;at('csucs',{x:e[0]-v[0],y:e[1]-v[1],s,r:(T<.97?cl((f[0]-e[0])/60+.5)*2-1:0)*22+4*sin(t*1.700)},()=>put('csucs'))}
  if(tt>6)at('katica',{x:9*w(13),y:-7*w(13),r:-6*w(6.500)},()=>put('katica',sm((tt-6)/1.500)));
  if(hB>=1){put('haz');const q=sm((tt-9.300)/1.500);at('lanyka_body',{r:1.500*w(3.700)*q},()=>{put('lanyka_armR');put('lanyka_body');head('lanyka',t,2.900,4*w(3.700)*q);at('lanyka_armL',{r:m*q*pulse(t,7,1,4.300,.4)*(13*sin(t*7.500))},()=>put('lanyka_armL'))});put('korlat')}
  else if(hA>0){H_('haz');['armR','body','head','armL'].forEach(k=>put('lanyka_'+k,sm((hB-.3)/.35)));H_('korlat')}
  at('csiga',{x:calm?0:-16*w(47),w:1+.03*w(2.400)},()=>put('csiga'));
  /* the educator keeps an eye on everyone */
  const nod=m*pulse(t,8,4.500,6,.5);
  at('nev_body',{h:1+.005*w(4.200)},()=>{put('nev_armL');put('nev_body');at('nev_armR',{r:m*3*sin(t*5)*pulse(t,8,1,3,.4)},()=>put('nev_armR'));head('nev',t,.4,1.800*w(5.300)+5*nod)});
  /* the girl waters the bean */
  const CY=6.400,pour=m?pulse(t,CY,.5,3.700,.55):.5,aR=11*pour-3*(1-pour);
  at('lany_body',{r:1.200*w(CY)},()=>{at('lany_armL',{r:4*w(3.200)},()=>put('lany_armL'));put('lany_body');at('lany_armR',{r:aR},()=>put('lany_armR'));head('lany',t,2.100,3.500*pour-1+1.200*w(3.900))});
  if(m){const p=V.lany_armR,q=V.csepp,a=aR*deg,x0=p[0]+(q[0]-p[0])*cos(a)-(q[1]-p[1])*sin(a),y0=p[1]+(q[0]-p[0])*sin(a)+(q[1]-p[1])*cos(a);
    for(let i=0;i<9;i++){const L=.62,b=t/L+i/9,u=b-floor(b),born=t-u*L;if(pulse(born,CY,.5,3.700,.55)<.9)continue;const z=((i*37+floor(b)*53)%17)/17-.5,x=x0+(20+13*z)*u,y=y0+4+10*u+62*u*u,r=3.300+z;
      c.globalAlpha=u>.85?(1-u)/.15:1;c.beginPath();c.ellipse(x,y,r*.8,r*1.300,-.35+.35*u,0,7);c.fillStyle='#8cc6e0';c.fill();c.lineWidth=1.200;c.strokeStyle='#47718a';c.stroke();c.globalAlpha=1}}
  fly('lepke0',56,34,13,1.200);
  /* the builder lifts a block and puts it back */
  const up=m*pulse(t,5.600,1.400,3.300,.55);
  at('fiu_body',{r:1*w(5.600)},()=>{put('fiu_body');head('fiu',t,3.300,-4*up+2*w(4.100))});put('kockak');
  at('fiu_kocka',{y:-15*up,r:6*up*sin(t*4.500)},()=>put('fiu_kocka'));
  at('fiu_armL',{y:-9*up,r:9*up},()=>put('fiu_armL'));at('fiu_armR',{y:-9*up,r:-9*up},()=>put('fiu_armR'));
}
function size(){
  const b=world.getBoundingClientRect(),d=min(b.width>900?1.5:2,devicePixelRatio||1),px=parseFloat(getComputedStyle(still).objectPosition)/100||.72;
  W=b.width;H=b.height;cv.width=Math.round(W*d);cv.height=Math.round(H*d);const s=max(W/1920,H/1080);k=s*d;ox=(W-1920*s)*px*d;oy=(H-1080*s)*d;
}
const step=now=>{raf=0;const dt=min(.05,(now-last)/1000);last=now;clock+=dt;try{draw(clock)}catch(e){fail();return}if(!paused&&onScreen)raf=requestAnimationFrame(step)};
const run=()=>{if(!raf&&!paused&&onScreen&&!reduce){last=performance.now();raf=requestAnimationFrame(step)}};
/* the finished drawing is already in the page; it is only swapped for the empty garden if the film can really start */
const done=still.src;let dead=false;still.src='kepek/kert.webp';
const fail=()=>{if(dead)return;dead=true;paused=true;cv.remove();playBtn.hidden=true;still.src=done};
const patience=setTimeout(()=>{if(!cv.isConnected)fail()},5000);
atlas.onerror=fail;still.onerror=()=>{still.onerror=null;fail()};
const ready=()=>{if(!atlas.complete||!sketch.complete||!atlas.naturalWidth||!sketch.naturalWidth||cv.isConnected||dead)return;clearTimeout(patience);try{draw(0)}catch(e){fail();return}
  world.append(cv);size();
  if(reduce){m=0;clock=99.500;draw(clock)}else{playBtn.hidden=false;setBtn();draw(0);run()}
  new ResizeObserver(()=>{size();draw(clock)}).observe(world);
  playBtn.onclick=()=>{paused=!paused;setBtn();run()};
  new IntersectionObserver(es=>{onScreen=es[0].isIntersecting;run()}).observe(world);
  window.__film={calm:()=>{calm=true},draw:t=>{paused=true;clock=t;draw(t)}};
};
atlas.onload=sketch.onload=ready;sketch.onerror=fail;atlas.src='kepek/figurak.webp';sketch.src='kepek/vazlat.webp';
})();

