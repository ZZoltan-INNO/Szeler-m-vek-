/* hero: cut-out film. Every figure is one finished drawing; only whole drawings move, so lines never flicker. */
const root=document.documentElement,world=$('world'),still=$('still'),playBtn=$('playBtn');
const pIc=p=>p?'<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M5 3l10 6-10 6z" fill="currentColor"/></svg>':'<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 3h3.500v12H4zM10.500 3H14v12h-3.500z" fill="currentColor"/></svg>';
let paused=false,onScreen=true;
const setBtn=()=>{playBtn.innerHTML=pIc(paused);playBtn.setAttribute('aria-label',paused?'Animáció indítása':'Animáció megállítása')};
(()=>{
const FILM=/*DATA*/null/*END*/;
const R=FILM.s,V=FILM.p,cv=document.createElement('canvas'),c=cv.getContext('2d');if(!c)return;
cv.setAttribute('aria-hidden','true');
const {sin,cos,PI,min,max,abs,floor}=Math,cl=x=>min(1,max(0,x)),deg=PI/180,sm=x=>{x=cl(x);return x*x*(3-2*x)};
const back=x=>{x=cl(x)-1;return 1+2.4*x*x*x+1.4*x*x};
const pulse=(t,T,a,b,e)=>{t=((t%T)+T)%T;return sm((t-a)/e)*(1-sm((t-b)/e))};
let atlas=new Image(),W=0,H=0,k=1,ox=0,oy=0,clock=0,last=0,raf=0,m=1;
const HOLD=.6,GROW=4.4;
const put=(n,al)=>{const q=R[n];if(!q)return;if(al!==undefined)c.globalAlpha=al;c.drawImage(atlas,q[0],q[1],q[2],q[3],q[4],q[5],q[6],q[7]);if(al!==undefined)c.globalAlpha=1};
/* run f with the paper turned (degrees), scaled and shifted around a pivot */
const at=(p,o,f)=>{const v=typeof p==='string'?V[p]||[R[p][4]+R[p][6]/2,R[p][5]+R[p][7]/2]:p;c.save();c.translate(v[0]+(o.x||0),v[1]+(o.y||0));if(o.r)c.rotate(o.r*deg);if(o.s!==undefined||o.w!==undefined)c.scale((o.s??1)*(o.w??1),o.s??1);if(o.h)c.scale(1,o.h);c.translate(-v[0],-v[1]);f();c.restore()};
const along=u=>{const P=V.ut,x=cl(u)*(P.length-1),i=min(P.length-2,floor(x)),f=x-i;return [P[i][0]+(P[i+1][0]-P[i][0])*f,P[i][1]+(P[i+1][1]-P[i][1])*f]};
const head=(n,t,off,r,extra)=>at(n+'_head',{r,...extra},()=>put(n+(m&&((t+off)%4.3<.13||(t+off)%11.7<.12)?'_headb':'_head')));
function draw(t){
  const g=cl((t-HOLD)/GROW),T=min(1,g/.72),hs=g<.62?0:back((g-.62)/.34),w=(p,f=0)=>m*sin(t*2*PI/p+f);
  c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);c.setTransform(k,0,0,k,ox,oy);
  if(g>0)put('arnyek',sm((g-.15)/.7));
  [[0,16,71,0],[1,-13,83,1],[2,20,59,2]].forEach(([i,a,p,f])=>at([0,0],{x:a*w(p,f)},()=>put('felho'+i)));
  at('madar0',{r:-13*m*pulse(t,6.500,1,1.500,.18)-13*m*pulse(t,6.500,2.100,2.500,.18),y:-9*m*pulse(t,9,5,5.120,.14)},()=>put('madar0'));
  at('madar1',{r:9*m*pulse(t,7.300,3,4.200,.25),y:-7*m*pulse(t,7.300,5.600,5.720,.14)},()=>put('madar1'));
  const fly=(n,dx,dy,p,f)=>{const a=t*2*PI/p+f,fl=.42+.58*abs(cos(t*(8+2*sin(a))+f));at(n,{x:m*dx*sin(a)+(n==='lepke0'?26:0),y:(n==='lepke0'?-125:0)+m*(dy*sin(2*a)+4*sin(t*3+f)),r:m*10*cos(a),w:m?fl:1},()=>put(n))};
  fly('lepke1',58,26,17,0);
  /* stem: uncovered from the bean upwards, a young shoot leads the way */
  if(T>.02){const e=along(T);c.save();if(T<1){c.beginPath();c.rect(e[0]-260,e[1]+16,520,500);c.arc(e[0],e[1]+18,30,0,7);c.clip()}put('szar');c.restore()}
  const house=f=>{if(hs>0)at('haz',{s:hs},f)};
  house(()=>at('hinta_ko',{r:7.500*w(3.4)},()=>{put('hinta_ko');at('hinta_body',{r:-2.500*w(3.4,-.5)},()=>{put('hinta_body');put('hinta_armL');put('hinta_armR');head('hinta',t,1.3,-5*w(3.4,-.7))})}));
  const grow=(n,at0,d,r)=>{const s=back((T-at0)/d);if(T>at0)at(n,{s:max(0,s),r},()=>put(n))};
  const lv=i=>grow('level'+String(i).padStart(2,'0'),.08+i*.074,.17,(1.5+i%3*.4)*w(5.2+i%4*.6,i*1.3));
  lv(0);lv(1);grow('sziklevel',.02,.14,2*w(5));
  const sq=1+.035*sin(cl((t-HOLD+.25)/.5)*PI);at('bab',{w:sq,h:2-sq},()=>{put('bab0');if(g>0)put('bab1',sm((g-.15)/.7))});
  for(let i=2;i<12;i++)lv(i);
  [.16,.34,.51,.66,.82].forEach((a,i)=>grow('inda'+i,a,.16,2.500*w(4.600+i*.3,i)));
  [.22,.39,.54,.68].forEach((a,i)=>grow('huvely'+i,a,.18,4*w(3.800+i*.35,i*2)));
  for(let i=0;i<6;i++)grow('virag'+i,.07+i*.135,.16,1.800*w(4.400+i*.25,i*.9));
  if(T<1&&T>.03){const e=along(T),v=V.csucs,s=min(1,T*6)*min(1,(1-T)*7);at('csucs',{x:e[0]-v[0],y:e[1]-v[1],s,r:7*sin(t*3)},()=>put('csucs'))}
  if(T>.6)at('katica',{x:9*w(13),y:-7*w(13),s:back((T-.6)/.15),r:-6*w(6.500)},()=>put('katica'));
  house(()=>{put('haz');at('lanyka_body',{r:1.500*w(3.700)},()=>{put('lanyka_armR');put('lanyka_body');head('lanyka',t,2.900,4*w(3.700));at('lanyka_armL',{r:m*pulse(t,7,1,4.300,.4)*(13*sin(t*7.500))},()=>put('lanyka_armL'))});put('korlat')});
  at('csiga',{x:-16*w(47),w:1+.03*w(2.400)},()=>put('csiga'));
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
  const b=world.getBoundingClientRect(),d=min(2,devicePixelRatio||1),px=parseFloat(getComputedStyle(still).objectPosition)/100||.72;
  W=b.width;H=b.height;cv.width=Math.round(W*d);cv.height=Math.round(H*d);const s=max(W/1920,H/1080);k=s*d;ox=(W-1920*s)*px*d;oy=(H-1080*s)*d;
}
const step=now=>{raf=0;const dt=min(.05,(now-last)/1000);last=now;clock+=dt;draw(clock);if(!paused&&onScreen)raf=requestAnimationFrame(step)};
const run=()=>{if(!raf&&!paused&&onScreen&&!reduce){last=performance.now();raf=requestAnimationFrame(step)}};
still.src='kepek/kert.webp';
const fail=()=>{cv.remove();playBtn.hidden=true;still.src='kepek/nap.webp'};
atlas.onerror=fail;still.onerror=()=>{still.onerror=null;fail()};
atlas.onload=()=>{
  world.append(cv);size();
  if(reduce){m=0;clock=99;draw(clock)}else{playBtn.hidden=false;setBtn();draw(0);run()}
  new ResizeObserver(()=>{size();draw(clock)}).observe(world);
  playBtn.onclick=()=>{paused=!paused;setBtn();run()};
  new IntersectionObserver(es=>{onScreen=es[0].isIntersecting;run()}).observe(world);
  window.__film={draw:t=>{paused=true;clock=t;draw(t)}};
};
atlas.src='kepek/figurak.webp';
})();

