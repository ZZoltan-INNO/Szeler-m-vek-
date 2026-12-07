const fs=require('fs'),vm=require('vm'),{execFileSync}=require('child_process');
const html=fs.readFileSync(process.argv[2]||'../kalkulator.html','utf8');
const src=html.slice(html.indexOf('var DEF='),html.indexOf('/* ---------- Állapot'));
const ctx={};vm.createContext(ctx);vm.runInContext(src+';this.DEF=DEF;this.GROUPS=GROUPS;this.run=run;this.mk=mk;this.PRESETS=PRESETS;',ctx);
const {DEF,GROUPS,run,mk,PRESETS}=ctx;
let rnd=s=>{let x=s;return()=>(x=(x*1103515245+12345)%2147483648)/2147483648};const r=rnd(42);
const cases=PRESETS.map(p=>mk(p.p));
for(let i=0;i<400;i++){const p=mk({});GROUPS.forEach(g=>g.f.forEach(f=>{
  if(f.t==='check')p[f.k]=r()<.5?1:0;else if(f.k==='form')p.form=r()<.5?'nonprofit':'forprofit';else if(f.k==='carerClass'||f.k==='helperClass')p[f.k]='ABCDEFGH'[Math.floor(r()*8)].replace('H','HJ');else if(f.k==='staffYears')p[f.k]=Math.floor(r()*14);else if(f.t==='button'){}else if(f.k==='horizon')p.horizon=[36,60,120][Math.floor(r()*3)];
  else{const lo=f.min,hi=Math.min(f.max,f.k.match(/renov|furniture|garden/)?20e6:f.max);let v=lo+r()*(hi-lo);v=Math.round(v/f.step)*f.step;p[f.k]=+v.toFixed(4)}}));cases.push(p)}
for(let i=0;i<400;i++){const p=mk({});for(const k in DEF){if(typeof DEF[k]==='number'&&!['horizon','units','kids','helpers','ownerWorks','funded','vatOn'].includes(k))p[k]=+(DEF[k]*(0.5+r())).toFixed(2)}p.units=1+Math.floor(r()*5);p.kids=3+Math.floor(r()*6);p.helpers=p.kids>5?1:0;p.funded=r()<.5?1:0;p.ownerWorks=r()<.5?1:0;p.form=r()<.5?'nonprofit':'forprofit';p.stagger=Math.floor(r()*8);p.occ=Math.min(100,p.occ);p.attend=Math.min(100,p.attend);p.openMonths=Math.min(12,Math.round(p.openMonths));p.feeMonths=Math.min(12,Math.round(p.feeMonths));p.ramp=Math.max(1,Math.round(p.ramp));cases.push(p)}
fs.writeFileSync('cases.json',JSON.stringify(cases));
const py=JSON.parse(execFileSync('python3',[__dirname+'/indep.py','cases.json'],{maxBuffer:1e8}).toString());
let bad=0,maxrel=0;const close=(a,b)=>{if(a===null||b===null)return a===b;if(!isFinite(a)||!isFinite(b))return a===b||(!isFinite(a)&&!isFinite(b));const d=Math.abs(a-b),rel=d/Math.max(1,Math.abs(b));if(rel>maxrel&&d>1e-3)maxrel=rel;return d<1e-3||d/Math.max(1,Math.abs(a))<1e-6};
cases.forEach((c,i)=>{const j=run(c),q=py[i];if(q.feeBE===null)q.feeBE=Infinity;if(q.occBE===null)q.occBE=Infinity;
  const ok=close(j.st.profit,q.st)&&close(j.need,q.need)&&j.pay===(q.pay??null)&&close(j.feeBE,q.feeBE===1e999?Infinity:q.feeBE)&&j.years.every((y,k)=>close(y.profit,q.yrs[k]));
  const I=v=>isFinite(v)?v:1e12;const okBE=Math.abs(I(j.feeBE)-I(q.feeBE))<1&&Math.abs(I(j.occBE)-I(q.occBE))<0.01;const _x=Math.abs((j.feeBE===Infinity?1e12:j.feeBE)-(q.feeBE===Infinity||q.feeBE==null?1e12:q.feeBE))<1&&Math.abs((j.occBE===Infinity?1e12:j.occBE)-(q.occBE==null?1e12:q.occBE))<0.01;
  if(!ok||!okBE){bad++;if(bad<6)console.log('ELTÉRÉS',i,j.st.profit,q.st,j.need,q.need,j.pay,q.pay,j.feeBE,q.feeBE,j.occBE,q.occBE)}});
const pos=cases.filter((c,i)=>py[i].st>0).length,pays=cases.filter((c,i)=>py[i].pay).length;console.log('nyereséges',pos,'megtérül',pays);console.log('esetek',cases.length,'eltérés',bad,'max rel',maxrel);
