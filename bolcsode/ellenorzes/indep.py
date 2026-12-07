# Független újraszámolás a szabályokból (nem a JS-ből másolva)
import json,sys,random
WT=[[357420,431020,431020,431020,439070,493120,493120,505770],[358570,431020,432170,432170,439070,493120,493120,505770],[358570,431020,432170,432170,443670,505770,505770,529920],[358570,432170,432170,435620,448270,514970,514970,543720],[359720,433320,433320,441370,454020,525320,525320,563270],[360870,433320,434470,445970,458620,534520,534520,588570],[362020,437920,437920,450570,463220,557520,557520,601220],[365470,441370,441370,456320,468970,582820,582820,612720],[368920,448270,448270,463220,475870,596620,596620,624220],[373520,454020,454020,470120,482770,606970,606970,652970],[376970,460920,460920,478170,485070,611570,611570,670220],[380420,467820,467820,485070,487370,619620,619620,698970],[383870,474720,474720,493120,495420,641470,641470,726570],[387320,481620,481620,500020,502320,662170,662170,754237]]
def model(p, m=None, steady=False):
    y = 0 if steady else (m-1)//12
    gF=(1+p['feeGrowth']/100)**y; gW=(1+p['wageGrowth']/100)**y; gC=(1+p['costGrowth']/100)**y; gS=(1+p['supGrowth']/100)**y
    def kids(mm):
        tot=0
        for i in range(int(p['units'])):
            o=1+i*p['stagger']
            if steady: tot+=p['kids']*p['occ']/100
            elif mm>=o: tot+=p['kids']*p['occ']/100*min(1,(mm-o+1)/max(1,p['ramp']))
        return tot
    opened=[i for i in range(int(p['units'])) if steady or m>=1+i*p['stagger']]
    nopen=len(opened); cap=nopen*p['kids']
    n=kids(m); nprev=n if steady else (kids(m-1) if m>1 else 0)
    vat=1+p['vatRate']/100 if p['vatOn'] else 1
    om=p['openMonths']/12
    feeT=p['fee']*gF
    if p['funded'] and p['form']=='nonprofit': feeT=min(feeT,max(p['fee'],p['feeCap']))
    fee=n*feeT*p['feeMonths']/12/vat
    meal=n*p['mealDays']*p['mealPrice']*gF*om/vat
    share=1 if p['form']=='nonprofit' else p['fpShare']/100
    ell=min(n*p['attend']/100*(p['openMonths']*250/12)/228,cap)
    sup=ell*p['supportFull']*gS*share/12 if p['funded'] else 0
    new=(0 if steady else max(0,n-nprev))+n*p['turnover']/100/12
    enr=new*p['enroll']*gF/vat
    CL=["A","B","C","D","E","F","G","HJ"]
    def mw(c): 
        b=322800 if c=='A' else 373200
        return (WT[int(p['staffYears'])][CL.index(c)] if p['funded'] else b), b
    def pot(c):
        m,b=mw(c); return m-b
    psh=1 if p['form']=='nonprofit' else p['potRefund']/100
    potrev=((max(0,nopen-(1 if p['ownerWorks'] else 0))*pot(p['carerClass'])+(p['subFte']*pot(p['carerClass']) if nopen>0 else 0)+nopen*p['helpers']*pot(p['helperClass']))*(1+p['szocho']/100)*psh) if p['funded'] else 0
    rev=fee+meal+sup+enr+potrev
    sz=1+p['szocho']/100
    staff=max(0,nopen-(1 if p['ownerWorks'] else 0))*p['wageCarer']*gW*sz
    staff+=nopen*p['helpers']*p['wageHelper']*gW*sz
    if nopen>0: staff+=p['subFte']*p['wageCarer']*gW*sz
    if nopen>=3: staff+=p['coord']*gW*sz
    if p['ownerWorks'] and nopen>0: staff+=p['ownerCost']*gW
    house=(p['rent']+p['util'])*gC
    fixed=sum(p[k] for k in ['insurance','accounting','cleaning','software','marketing','maint','other'])*gC
    mealc=n*p['mealDays']*p['mealCost']*gC*om
    toys=cap*p['toys']*gC/12
    hipa=max(0,fee+meal+enr-mealc-toys-p['cleaning']*gC)*p['hipa']/100
    sub=staff+house+fixed+mealc+toys+hipa
    cost=sub*(1+p['reserve']/100)
    return rev-cost
def run(p):
    st=model(p,steady=True)
    cum=-sum(p[k] for k in ['renov','furniture','garden','fire','equip','admin','launch'])
    mn=cum;pay=None;yrs=[]
    for m in range(1,int(p['horizon'])+1):
        pr=model(p,m); cum+=pr; mn=min(mn,cum)
        if pay is None and cum>=0: pay=m
        if (m-1)%12==0: yrs.append(0)
        yrs[-1]+=pr
    def be(key,lo,hi):
        f=lambda v: model({**p,key:v},steady=True)
        if f(lo)>=0: return 0
        if f(hi)<0: return float('inf')
        for _ in range(80):
            mid=(lo+hi)/2
            if f(mid)>=0: hi=mid
            else: lo=mid
        return hi
    return dict(st=st,need=max(0,-mn),pay=pay,yrs=yrs,feeBE=be('fee',0,5e6),occBE=be('occ',0,100))
if __name__=='__main__':
    cases=json.load(open(sys.argv[1]))
    import math
    fx=lambda v: None if isinstance(v,float) and math.isinf(v) else v
    print(json.dumps([{k:fx(v) for k,v in run(c).items()} for c in cases]))
