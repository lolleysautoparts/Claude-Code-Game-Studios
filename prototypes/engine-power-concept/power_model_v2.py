# PROTOTYPE - NOT FOR PRODUCTION
# Question: do the F1-F9 power extensions in 04-cars-engines-kits.md work when actually run?
# Date: 2026-12-25
"""Standalone. Reads engines.json only. DOC flags switch individual doc formulas back on, to show what they did."""
import json,math,pathlib,sys,time
from functools import lru_cache
HEAT=2.99e6; CP,R,P0,T0=1005.,287.,101325.,298.; PSI=6894.76; LBM=132.277; RHOX=.45
ENG=pathlib.Path(__file__).with_name('engines.json')
E={k:(v['displacement_l'],v['compression'],v['stock_boost_psi'],tuple(v['hp']),tuple(v['torque_lbft']),v['redline'])
   for k,v in json.load(open(ENG)).items() if k!='_schema'}
clamp=lambda x,a,b:max(a,min(b,x))
def fmep(r): n=r/1000; return (.97+.15*n+.03*n*n)*1e5
def eta(cr,bp): return .82*(1-cr**-.3)*(1-.06*min(1,bp/(10*PSI)))
def bmep(tq,L): return tq*1.35582*4*math.pi/(L*1e-3)
# ---------- parts data. ALL ASSUMED (general knowledge), not sourced ----------
CAT,CHAMBER,STRAIGHT=3,4,1                  # N_dev, doc values (each is worth .3 dynamic head)
def exh(d,m=3.8,bends=4,dev=(CAT,CHAMBER),kb=1.): return dict(d=d,m=m,bends=bends,dev=tuple(dev),kb=kb)
def cold(d,m=2.4,bends=4,out=2.0,thr=2.5,kb=1.): return dict(d=d,m=m,bends=bends,out=out,thr=thr,kb=kb)
def turbo(W,PR,AR=.63,brg=1.,gate=38,seq=False): return dict(W=W,PR=PR,AR=AR,brg=brg,gate=gate,seq=seq)
STOCK={ # exhaust, injector total cc/min, pump L/h, torque rating lb-ft, + turbo hardware
 '2JZ-GE':    dict(ex=exh(2.36),cc=6*330,pump=190,tq=400),
 '2JZ-GTE':   dict(ex=exh(2.75),cc=6*550,pump=250,tq=550,turbo=turbo(48,2.4,seq=True),V=7,kpos=.9,cold=cold(2.25,thr=2.75)),
 '13B-REW':   dict(ex=exh(2.6,dev=(CAT,CAT,CHAMBER)),cc=2*550+2*850,pump=230,tq=300,turbo=turbo(40,2.3,seq=True),V=6,kpos=.9,cold=cold(2.25)),
 'F20C':      dict(ex=exh(2.36),cc=4*370,pump=150,tq=260),
 'D16Y8':     dict(ex=exh(1.9),cc=4*240,pump=110,tq=180),
 'B16B':      dict(ex=exh(2.25),cc=4*290,pump=130,tq=180),
 'Ranger 4.0':dict(ex=exh(2.5,m=4.5),cc=6*230,pump=190,tq=340),
 'Ranger 2.3':dict(ex=exh(2.1,m=4.5),cc=4*240,pump=140,tq=230)}
TURBOS={'Small':(36,2.6),'Medium':(48,2.8),'Large':(65,3.2),'Huge':(90,3.6)}
FUEL={'87':(87,11.8,12.8,.74),'91':(91,11.8,12.8,.74),'93':(93,11.8,12.8,.74),'100':(100,11.8,12.8,.74),'E85':(105,8.2,8.9,.785)}
# ---------- F2 pipes ----------
def heads(p): return .02*p['m']/(p['d']*.0254)+.3*(p['bends']*p['kb']+sum(p.get('dev',())))
def area(d): return math.pi*(d*.0254)**2/4
def ex_drop(p,m,doc=()):
    v=m*1.08/(RHOX*area(p['d'])); d0=heads(p)*.5*RHOX*v*v
    if 'incomp' in doc: return d0,v
    return math.sqrt(P0*P0+2*P0*d0)-P0, v      # compressible: gas gets denser as pressure builds
def cold_drop(p,m,rho,doc=()):
    v=m/(rho*area(p['d'])); d=heads(p)*.5*rho*v*v
    if 'cones' not in doc:                      # size mismatch at compressor outlet and throttle, tapered (half of sharp-edge loss)
        for port in (p['out'],p['thr']):
            small,big=min(area(port),area(p['d'])),max(area(port),area(p['d']))
            vs=m/(rho*small); k=(1-small/big)**2 if (port==p['out'])==(area(port)<area(p['d'])) else .5*(1-small/big)
            d+=.5*k*.5*rho*vs*vs
    return d
def vol_L(p): return area(p['d'])*p['m']*1000
def slow(v): return .08*max(0,1-v/70)**2        # breathing lost when non-turbo exhaust gas is slow
# ---------- one operating point at a fixed manifold boost ----------
def state(e,b,rpm,bp,ve,ref,doc):
    L,c0,*_=E[e]; vol=L*1e-3*rpm/120; kind=b['kind']; cr=b['cr']
    drop=ex=0.; m=ve*vol*(P0+bp)/(R*T0); T=T0; relax,last=1.,0.; dT=0; x=0; pt=0; fac=1; eff=1; ic=0; core=0
    for i in range(60):
        m0=m
        if kind:
            W=m*LBM; Wc=W/(1-min(.15,sum(.02*(1-q) for q in b['Q'])))
            if kind=='pd': eff=b['pd_eff'] if 'pdmap' not in doc else clamp(.76-1.5*(Wc/b['turbo']['W']-.65)**2,.5,.76)
            else:
                Wm=b['turbo']['W']*(.5 if b['turbo']['seq'] and rpm<4500 else 1); x=Wc/Wm
                eff=clamp(.76-1.5*(x-.65)**2,.50,.76)
            ic=min(.85,b['kpos']*(1-math.exp(-3.9*b['V']/max(W,.1)))) if b['V'] else 0
            dT=T0*(((P0+bp+drop)/P0)**.286-1)/eff; T=T0+dT*(1-ic)
        rho=(P0+bp)/(R*T)
        ex,v=ex_drop(b['ex'],m,doc)
        if ref is None: net=0; sc=0
        else:
            net=ex-(ex_drop(STOCK[e]['ex'],m,doc)[0] if 'exref' in doc else ref['ex'])
            sc=0 if (kind=='turbo' or 'slow' in doc) else slow(v)-ref['slow']
        if kind=='turbo' and 'ar' not in doc:   # turbine back-pressure minus the boost pushing the pistons down
            y=m*LBM/(Wm*(b['turbo']['AR']/.63)**.6); pt=bp*(min(3,.7+.8*y*y)-1)
            net+=pt-(ref['pt'] if ref else pt)
        fac=max(.05,(1-.25*net/P0)*(1-sc))
        mn=ve*fac*vol*rho; step=mn-m; relax=max(.05,relax*.5) if step*last<0 else min(1,relax*1.1); last=step; m+=relax*step
        if kind:
            core=.5*(m*LBM/(3*b['V']))**2*PSI*(1 if 'core' in doc else 2./rho) if b['V'] else 0
            if 'core' in doc: core=min(5*PSI,core)
            drop=cold_drop(b['cold'],m,rho,doc)+core
        if i>3 and abs(m-m0)<1e-7*m: break
    ind=ve*rho*HEAT*eta(cr,bp)*fac; sweep=L*1e-3/(4*math.pi)
    tq=(ind-fmep(rpm)-net)*sweep
    if kind in('pd','cent'): tq-=m*CP*dT/.95/(rpm*math.pi/30)
    return dict(m=m,T=T,x=x,pr=(P0+bp+drop)/P0,tq=tq/1.35582,ind=ind*sweep/1.35582,ex=ex,pt=pt,slow=slow(v),v=v,
                drop=drop,ic=ic,eff=eff,bp=bp,vef=ve*fac,iters=i+1,core=core)
# ---------- VE refit: full model with stock hardware must hit factory torque ----------
def stock_build(e):
    s=STOCK[e]; b0=E[e][2]
    return dict(kind='turbo' if b0 else None,cr=E[e][1],set=b0,spring=0,Q=(1,),turbo=s.get('turbo'),V=s.get('V',0),kpos=s.get('kpos',1),
        cold=s.get('cold'),ex=s['ex'],cc=s['cc'],pump=s['pump'],fuel='93',s=0,C=100,tqr=s['tq'],rpmr=E[e][5]*1.05,ks=2 if e=='13B-REW' else 1)
def curve(rpm,vt,vh,rt,rh):
    if rpm<=rt: x=(rt-rpm)/rt; return vt*(1-.12*x-.35*x*x)
    if rpm<=rh: return vt+(vh-vt)*(rpm-rt)/(rh-rt)
    return vh*(1-1.6*((rpm-rh)/rh))
@lru_cache(None)
def fit(e):
    L,_,b,(hp,rh),(tq,rt),_r=E[e]; sb=stock_build(e); o=[]
    for r,t in((rt,tq),(rh,hp*5252/rh)):
        lo,hi=.3,2.
        for _ in range(40):
            mid=(lo+hi)/2
            if state(e,sb,r,b*PSI,mid,None,())['tq']<t: lo=mid
            else: hi=mid
        o.append(lo)
    return o[0],o[1],rt,rh
def base_ve(e,rpm):                             # sim.py's own fit (extensions off)
    L,cr,b,(hp,rh),(tq,rt),_=E[e]
    T=T0*(1+(((P0+b*PSI)/P0)**.286-1)/.72*.3); rho=(P0+b*PSI)/(R*T)
    n=lambda t,r:(bmep(t,L)+fmep(r))/(rho*HEAT*eta(cr,b*PSI))
    return curve(rpm,n(tq,rt),n(hp*5252/rh,rh),rt,rh)
def ve_at(e,rpm,doc=()): return base_ve(e,rpm) if 'nofit' in doc else curve(rpm,*fit(e))
# ---------- F4 spool ----------
def spool_rpm(e,b,W,doc=()):
    L=E[e][0]; t=b['turbo']
    s=clamp(3000*((W/L)/15)**.6*(t['AR']/.63)**.4*t['brg'],1800,7000)
    if 'fill' in doc: return s
    V=vol_L(b['cold'])+.45*b['V']-10            # litres beyond a 10 L reference system
    air=ve_at(e,s)*L*1e-3*s/120*1.18*1.4        # rough kg/s at spool
    return clamp(s+500*1.18*V*1e-3*(12/14.7)/(.3*air),1500,8000)   # 500 rpm/s sweep, 30% spare flow fills the pipes
@lru_cache(None)
def refpt(e,rpm):                               # stock engine at this rpm: what the factory numbers already include
    return point(e,stock_build(e),rpm,(),True)
def point(e,b,rpm,doc=(),isref=False):
    ref=None if isref else refpt(e,rpm)
    ve=ve_at(e,rpm,doc)*min(1,.85+.1875*b['C']/100); kind=b['kind']; flags=set(); held=0
    go=lambda bp:state(e,b,rpm,bp,ve,ref,doc)
    if not kind: st=go(0.)
    elif kind=='pd':
        bp=0; k=b['D']*b['r']/(.5*E[e][0])
        for i in range(60):
            st=go(bp); ev=.9 if 'pd' in doc else clamp(.97-600*math.sqrt(max(bp,0)/(10*PSI))/(b['r']*rpm),.3,.95)   # rotor leakage matters at low speed
            n=clamp(P0*(k*ev/(st['vef'] if 'pd' not in doc else ve)*(1 if 'pd' in doc else st['T']/T0)-1),0,b.get('relief',20)*PSI)   # relief = bypass valve setting, psi
            if abs(n-bp)<10: break
            bp=.5*(bp+n)
        held=bp/PSI
        if b['r']*rpm>b.get('bl_max',14000): flags.add('blower overspeed')
    else:
        t=b['turbo']; pcap=14.7*(t['PR']-1); W=60.
        if kind=='cent': tgt=lambda W:b['pred']*(rpm/E[e][5])**2
        else:
            p=max(b['spring'],b['set']); seq=t['seq'] and rpm<4500
            sp=spool_rpm(e,b,t['W']*(.5 if t['seq'] and rpm<4500 else 1),doc); 
            def tgt(W):
                h=min(40,p+(0 if isref else clamp(10*(1-p/pcap-.55*(t['gate']/38)**2*40/max(W,5)),0,8)))
                if t['seq']: h-=2*max(0,1-abs(rpm-4500)/200)
                return max(0,h*min(1,(rpm/sp)**2) if 'spool' in doc else min(h,12*(rpm/sp)**3))
        for i in range(12):                     # wastegate creep loop; gain <0.7 so it always settles
            h=tgt(W); st=go(h*PSI)
            if abs(st['m']*LBM-W)<.02: break
            W=st['m']*LBM
        held=h; ok=lambda s:s['x']<=1 and s['pr']<=t['PR']
        if not ok(st):                          # bisection, not "repeat until stable"
            flags.add('choke' if st['x']>1 else 'pressure ratio'); z=go(0.)
            if not ok(z):
                flags.add('turbo too small'); st=dict(z); f=min(1,1/z['x']); st['tq']=(z['tq'])*1-z['ind']*(1-f); st['m']*=f; st['x']=1; st['ind']*=f
            else:
                lo,hi=0.,h*PSI
                for _ in range(16):
                    mid=(lo+hi)/2; s=go(mid)
                    if ok(s): lo,st=mid,s
                    else: hi=mid
                if lo==0: st=z
    if isref: return st
    W=st['m']*LBM; bst=st['bp']/PSI; aki,ar,an,dens=FUEL[b['fuel']]
    # F8
    afr=an+(ar-an)*clamp(bst/5,0,1); need=60*W/afr
    if 'fuel' in doc: cap=min(b['cc']*.85/10.5,1.65*b['pump']*(1-.015*bst))
    else: lbL=dens*2.2046; cap=min(b['cc']*.85*.06*lbL,b['pump']*lbL*(1-.015*bst))
    phi=cap/need if W>=1 else 9; pc=clamp(phi,.7,1)
    ff=1-.4*(1-pc) if ('fuel' in doc or phi>=.8) else .92*phi/.8
    s=b['s']; tq=(st['tq']-st['ind']*(1-ff))*(1+.004*s-.0008*s*s); tq=max(0,tq)
    if 'fuel' in doc: tq=max(0,st['tq']*ff*(1+.004*s-.0008*s*s))
    # F7
    K=(st['T']/T0)*((P0+st['bp'])/P0)**.28*(b['cr']/9)**.45
    tim=-.015*s if (s>=0 or 'timing' in doc) else .015*8*(1-math.exp(s/8))
    Kl=1.30+.012*(aki-91)+tim-.5*(1-pc); S=clamp((K-Kl)/.10,0,3)
    # F9
    U=min(2,max(tq/b['tqr'],(rpm/b['rpmr'])**2)*(1+.25*S)); wear=.2+60*max(0,U-1)**2+4*b['ks']*S
    return st|dict(rpm=rpm,hp=tq*rpm/5252,tq=tq,W=W,boost=bst,held=held,K=K,Kl=Kl,S=S,phi=phi,need=need,cap=cap,U=U,wear=wear,flags=flags,exp=st['ex']/PSI,dropp=st['drop']/PSI,Tc=st['T']-273.15)
def mk(e,**k): b=stock_build(e); b.update(k); return b
def run_pull(C,wear,confirmed=False):
    """Soft failure: returns (new condition, message). A pull can stop a part at 10, never fail it; only a confirmed pull from <=10 fails it."""
    if C<=10: return (0,'failed') if confirmed else (C,'blocked: confirm needed')
    return (10,'stopped') if C-wear<=10 else (C-wear,'ok')
def pull(e,b,doc=(),step=100): return [point(e,b,r,doc) for r in range(1500,E[e][5]+1,step)]
def summ(c):
    h=max(c,key=lambda p:p['hp']); t=max(c,key=lambda p:p['tq']); use=[p['hp'] for p in c if p['rpm']>=2500]
    return dict(hp=h['hp'],rh=h['rpm'],tq=t['tq'],rt=t['rpm'],avg=sum(use)/len(use),S=max(p['S'] for p in c),phi=min(p['phi'] for p in c),U=max(p['U'] for p in c),
        wear=max(p['wear'] for p in c),pk=h,maxb=max(p['boost'] for p in c),flags=set().union(*(p['flags'] for p in c)),margin=min(p['Kl']-p['K'] for p in c))
def safe(e,b,doc=(),step=400,tol=.05):
    """Highest boost setting with S=0, phi>=1, U<=1; returns (psi, what stops it)."""
    def why(p):
        z=summ(pull(e,b|{'set':p},doc,step)); r=[]
        if z['S']>0: r.append('knock')
        if z['phi']<1: r.append('fuel')
        if z['U']>1: r.append('strength')
        return r
    if why(0): return 0,why(0)
    lo,hi=0,40.
    if not why(40): return 40,['turbo limit']
    while hi-lo>tol:
        mid=(lo+hi)/2; lo,hi=(mid,hi) if not why(mid) else (lo,mid)
    return lo,why(hi)
# =============================== TESTS ===============================
FAILS=[]
def check(name,ok,detail=''):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}{'  '+detail if detail else ''}")
    if not ok: FAILS.append(name+' '+detail)
def tb(n,**k): W,PR=TURBOS[n]; return turbo(W,PR,**k)
def kit(e,size='Medium',psi=8,**k):
    d=dict(kind='turbo',turbo=tb(size),set=psi,V=12,kpos=1,cold=cold(2.5,out=2.0 if size=='Small' else 2.5,thr=2.5),ex=exh(3,dev=(CAT,STRAIGHT)),
           cc=99999,pump=9999,Q=(.9,)*4); d.update(k); return mk(e,**d)
def row(l,z,extra=''):
    p=z['pk']; print(f"  {l:44}{z['hp']:5.0f}@{z['rh']} {z['tq']:4.0f}@{z['rt']} avg {z['avg']:4.0f} boost {z['maxb']:4.1f}(at pk {p['boost']:4.1f}) air {p['W']:3.0f} x {p['x']:.2f} T {p['Tc']:3.0f}C knock-margin {z['margin']:+.3f} fuel {min(z['phi'],9):.2f} load {z['U']:.2f} wear {z['wear']:.1f} {','.join(sorted(z['flags']))} {extra}")
def main():
    t0=time.time()
    print('A. STOCK, all extensions on, 93 octane')
    for e in E:
        z=summ(pull(e,mk(e),step=50)); (hp,rh),(tq,rt)=E[e][3:5]; p=z['pk']; f=fit(e)
        row(e,z,f"VE {f[1]:.2f}/{f[0]:.2f} exhaust {p['exp']:.1f}psi")
        check(f'{e} within 1 hp',abs(z['hp']-hp)<=1,f"{z['hp']:.1f} vs {hp}; torque {z['tq']:.1f} vs {tq}")
        check(f'{e} safe on 93 (S=0, fuel>=1, load<=1)',z['S']==0 and z['phi']>=1 and z['U']<=1)
        for o in('91','87'):
            m=summ(pull(e,mk(e,fuel=o),step=250))['margin']
            if m<0: print(f'     note: {e} knocks on {o} octane, margin {m:+.3f}')
    print('\nB. HELD-OUT 2JZ-GE predicts 2JZ-GTE (real 320/315): GE breathing + GTE turbo, exhaust, compression')
    g=stock_build('2JZ-GTE'); z=summ(pull('2JZ-GE',g|{'set':11})); row('v2 full model',z)
    check('held-out within 10% hp and torque',abs(z['hp']/320-1)<.1 and abs(z['tq']/315-1)<.1,f"hp {100*(z['hp']/320-1):+.1f}%, tq {100*(z['tq']/315-1):+.1f}% (sim.py: +7.5%, +2.9%)")
    o=[summ(pull('2JZ-GE',g|{'set':11,'V':V,'turbo':turbo(W,2.4,seq=True),'ex':exh(d)}))['hp'] for V in(5,7,10) for W in(42,48,60) for d in(2.5,2.75,3)]
    print(f'  sensitivity to my ASSUMED GTE parts (core 5-10 L, turbos 42-60 lb/min, exhaust 2.5-3 in): {min(o):.0f}-{max(o):.0f} hp')
    print('\nC. DOC FORMULAS AS WRITTEN (each flag restores one)')
    for e in('2JZ-GTE','13B-REW'):
        z=summ(pull(e,mk(e),('nofit',))); print(f"  {e} stock, F3/F6 values dropped in without refitting breathing: {z['hp']:.0f} hp vs {E[e][3][0]}")
    b=kit('2JZ-GTE','Large',18,ex=STOCK['2JZ-GTE']['ex'])
    print(f"  Exhaust reference: 18 psi Large turbo on stock exhaust, doc {summ(pull('2JZ-GTE',b,('exref',)))['hp']:.0f} hp, fixed {summ(pull('2JZ-GTE',b))['hp']:.0f}")
    print('  Stock exhaust pressure psi, doc losses incompressible / fixed:',{e:(round(ex_drop(STOCK[e]['ex'],refpt(e,E[e][3][1])['m'],('incomp',))[0]/PSI,1),round(refpt(e,E[e][3][1])['ex']/PSI,1)) for e in E})
    hi,lo=[kit('F20C','Large',p) for p in(20,8)]
    print(f"  Spool: boost at 3000 rpm, F20C Large, when set to 8 / 20 psi: doc {point('F20C',lo,3000,('spool','fill'))['boost']:.1f}/{point('F20C',hi,3000,('spool','fill'))['boost']:.1f}, fixed {point('F20C',lo,3000)['boost']:.1f}/{point('F20C',hi,3000)['boost']:.1f}")
    b=kit('2JZ-GTE','Large',25,cc=6*300,pump=9999)
    for d in(('fuel',),()): z=summ(pull('2JZ-GTE',b,d)); print(f"  Fuel: 25 psi on 6x300cc, {'doc' if d else 'fixed'}: {z['hp']:.0f} hp, fuel ratio {z['phi']:.2f}")
    b=kit('2JZ-GTE','Large',25,V=3)
    for d in(('core',),()): z=summ(pull('2JZ-GTE',b,d)); print(f"  3 L core at 25 psi, {'doc 5 psi cap' if d else 'fixed, no cap '}: {z['hp']:.0f} hp, core loss {z['pk']['core']/PSI:.1f} psi, boost {z['pk']['boost']:.1f}, {','.join(z['flags'])}")
    print('  A/R 0.4/0.63/1.0/1.3 on 2JZ Medium 18 psi (peak hp, avg hp):')
    for d in(('ar',),()): print('    ','doc  ' if d else 'fixed',[(round(z['hp']),round(z['avg'])) for z in(summ(pull('2JZ-GTE',kit('2JZ-GTE','Medium',18,turbo=tb('Medium',AR=a)),d)) for a in(.4,.63,1.,1.3))])
    print('  Timing: safe boost, then hp, by degrees on 93, 2JZ Large, strong bottom end')
    sweep={}
    for d in(('timing',),()):
        o=[]
        for s in(0,-3,-6,-10,-13,-15):
            b=kit('2JZ-GTE','Large',10,s=s,tqr=2000); p,_=safe('2JZ-GTE',b,d,800,.2); o.append((s,round(p,1),round(summ(pull('2JZ-GTE',b|{'set':p},d,200))['hp'])))
        sweep[bool(d)]=o; print('    ','doc  ' if d else 'fixed',o)
    best=max(sweep[False],key=lambda q:q[2]); check('best timing is an interior value, not maximum retard',-13<best[0],f'best {best}')
    pdb=mk('Ranger 4.0',kind='pd',D=1.7,r=1.4,V=0,pd_eff=.6,turbo=turbo(60,3),cold=cold(3,.5,1,3,3),cc=9999,pump=999)
    print(f"  Blower 1.7 L x1.4 on Ranger 4.0, no intercooler: doc {point('Ranger 4.0',pdb,4000,('pd','pdmap'))['boost']:.1f} psi, fixed {point('Ranger 4.0',pdb,4000)['boost']:.1f} psi (doc ignores that hot air takes more room)")
    print('\nD. TURBO SIZE, F20C, 12 psi, fuel and strength removed')
    zz={}
    for n in TURBOS:
        c=pull('F20C',kit('F20C',n,12)); zz[n]=summ(c); row(n,zz[n]); print('       torque at 2500..8500:',[round(p['tq']) for p in c if p['rpm']%1000==500 and p['rpm']>2000],'boost:',[round(p['boost'],1) for p in c if p['rpm']%1000==500 and p['rpm']>2000])
    A,B=[point('F20C',kit('F20C',n,12),3500)['tq'] for n in('Small','Large')]
    check('small makes more torque at 3500',A>B,f'{A:.0f} vs {B:.0f}'); check('large makes more peak power',zz['Large']['hp']>zz['Small']['hp'],f"{zz['Large']['hp']:.0f} vs {zz['Small']['hp']:.0f}")
    check('small turbo chokes at 12 psi: boost fades by redline',pull('F20C',kit('F20C','Small',12))[-1]['boost']<11,f"{pull('F20C',kit('F20C','Small',12))[-1]['boost']:.1f} psi at 8800")
    c=pull('F20C',kit('F20C','Small',18))[-1]; check('DOC CLAIM: Small set to 18 psi fades below 8 psi at redline',c['boost']<8,f"{c['boost']:.1f} psi")
    a=[summ(pull('F20C',kit('F20C','Small',p),step=200))['hp'] for p in(8,12,18,25,35)]; m=[summ(pull('F20C',kit('F20C','Medium',p),step=200))['hp'] for p in(8,12,18,25,35)]
    print('  peak hp at 8/12/18/25/35 psi  Small',[round(q) for q in a],' Medium',[round(q) for q in m]); check('Small levels off, and Medium beats it at every setting from 12 up',a[-1]-a[-2]<1 and all(x<y for x,y in zip(a[1:],m[1:])))
    q=kit('F20C','Small',5,turbo=turbo(20,2.4)); z=summ(pull('F20C',q)); check('hopelessly small turbo warned, still runs','turbo too small' in z['flags'] and z['hp']>0,f"{z['hp']:.0f} hp")
    print('\nE. SAFE BOOST (max set psi; reason)')
    base=lambda **k:kit('F20C','Medium',8,tqr=2000,**k)
    f={o:safe('F20C',base(fuel=o)) for o in('87','91','93','100','E85')}; print('  F20C by fuel',{k:(round(v[0],1),v[1]) for k,v in f.items()})
    v=[q[0] for q in f.values()]; check('higher octane raises safe boost',v==sorted(v) and v[0]<v[-1])
    i=[safe('F20C',base(V=V))[0] for V in(0,4,8,16,28)]; print('  intercooler 0/4/8/16/28 L',[round(q,1) for q in i]); check('better intercooling raises safe boost',i[0]<i[1]<i[2]<i[3]<=i[4])
    i=[safe('F20C',base(cr=c))[0] for c in(12,11,10,9,8)]; print('  compression 12/11/10/9/8',[round(q,1) for q in i]); check('lower compression raises safe boost',i==sorted(i) and i[0]<i[-1])
    print('\nF. FUEL LIMIT, 2JZ-GTE Large 22 psi, E85/93')
    hp=[]
    for cc in(200,300,440,700,1000):
        z=summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',22,cc=6*cc,pump=700),step=200)); hp.append(z['hp']); print(f"   6x{cc}cc: {z['hp']:.0f} hp, fuel {z['phi']:.2f}, knock margin {z['margin']:+.2f}")
    check('small injectors cap power, big ones stop mattering',hp==sorted(hp) and hp[0]<.7*hp[-1] and hp[-1]-hp[-2]<2)
    a,c=[summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',18,cc=6*700,pump=400,fuel=o),step=200))['phi'] for o in('93','E85')]; check('E85 needs much more fuel flow',c<.8*a,f'{a:.2f} vs {c:.2f}')
    print('\nG. STRENGTH: pulls until stop, from condition 100')
    allok=True
    for e,p in(('13B-REW',12),('13B-REW',16),('13B-REW',22),('2JZ-GTE',24),('2JZ-GTE',35),('F20C',14)):
        z=summ(pull(e,kit(e,'Large',p))); C=100; n=0
        while C>10 and n<999: C-=z['wear']; n+=1
        warn=z['U']>1 or z['S']>0; allok&=(warn or z['wear']<=.2001) and n>1
        print(f"   {e} {p} psi: load {z['U']:.2f} knock {z['S']:.2f} wear/pull {z['wear']:.1f} -> stops at pull {n if n<999 else '449+'}; warned first: {warn}")
    check('every damaging build warned before pull 1, and a new part survives pull 1',allok)
    one=[C for C in range(11,101) if run_pull(C,84.2)[0]<10]; check('worst wear 84.2 never fails a part above 10 in one pull (needs the stop-at-10 rule; raw subtraction would)',not one and run_pull(10,.2)[1].startswith('blocked') and run_pull(10,.2,True)[0]==0)
    s=summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',10))); check('safe tune costs 0.2 per pull',abs(s['wear']-.2)<1e-9)
    print('\nH. PIPE SIZE')
    D=(1.5,2,2.25,2.5,2.75,3,3.5,4,5)
    def ds(t,f):
        o=[f(d) for d in D]; print(f"  {t}\n     dia  {list(D)}\n     peak {[round(q['hp'],1) for q in o]}\n     avg  {[round(q['avg'],1) for q in o]}"); return D[max(range(len(D)),key=lambda i:o[i]['hp'])],D[max(range(len(D)),key=lambda i:o[i]['avg'])]
    r=ds('charge pipe, 2JZ Large 18 psi (2.5 in ports)',lambda d:summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',18,cold=cold(d,out=2.5,thr=2.5)))));check('charge pipe has a middle best size',max(r)<5 and min(r)>1.5,f'peak {r[0]} in, avg {r[1]} in')
    print('     rpm reaching 12 psi:',[next(r for r in range(2000,6800,10) if point('2JZ-GTE',kit('2JZ-GTE','Large',18,cold=cold(d,out=2.5,thr=2.5)),r)['boost']>=12) for d in D])
    r=ds('charge pipe, DOC rules (no cone loss, no fill delay)',lambda d:summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',18,cold=cold(d,out=2.5,thr=2.5)),('cones','fill'))));print(f'     doc best: peak {r[0]}, avg {r[1]}')
    r=ds('exhaust, F20C non-turbo',lambda d:summ(pull('F20C',mk('F20C',ex=exh(d,dev=(CAT,STRAIGHT))))));check('non-turbo exhaust has a middle best size',max(r)<5 and min(r)>1.5,f'peak {r[0]} in, avg {r[1]} in')
    r=ds('exhaust, F20C non-turbo, DOC rules',lambda d:summ(pull('F20C',mk('F20C',ex=exh(d,dev=(CAT,STRAIGHT))),('slow',))));print(f'     doc best: peak {r[0]}, avg {r[1]}')
    r=ds('exhaust, 2JZ turbo Large 18 psi',lambda d:summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',18,ex=exh(d,dev=(CAT,STRAIGHT))))));check('TURBO exhaust has a middle best size',max(r)<5,f'peak {r[0]} in, avg {r[1]} in')
    a=[summ(pull('2JZ-GTE',kit('2JZ-GTE','Large',18,cold=cold(2.5,bends=n))))['hp'] for n in(0,2,4,8,12)]; print('  charge bends 0/2/4/8/12:',[round(q,1) for q in a]); check('some layout with bends beats the straightest',a[0]<max(a[1:]))
    print('\nI. LADDERS')
    def lad(t,e,rows):
        print(' ',t); z0=0
        for l,b in rows: row(l,summ(pull(e,b)))
    S=STOCK['13B-REW']; big=dict(kind='turbo',spring=7,Q=(.9,)*4)
    lad('RX-7 13B-REW','13B-REW',[('1 stock, 10 psi',mk('13B-REW')),
      ('2 +3 in exhaust, one cat',mk('13B-REW',ex=exh(3,dev=(CAT,STRAIGHT)))),
      ('3 +14 L front intercooler, 2.5 in pipes',mk('13B-REW',ex=exh(3,dev=(CAT,STRAIGHT)),V=14,kpos=1,cold=cold(2.5))),
      ('4 twins at 13 psi',mk('13B-REW',ex=exh(3,dev=(CAT,STRAIGHT)),V=14,kpos=1,cold=cold(2.5),set=13)),
      ('5 Large single 15 psi, stock fuel',kit('13B-REW','Large',15,V=14,cc=2800,pump=230,ex=exh(3,dev=(STRAIGHT,)))),
      ('6 Large 18 psi, E85, 6000cc, strong seals',kit('13B-REW','Large',18,V=14,cc=6000,pump=700,fuel='E85',tqr=480,ex=exh(3,dev=(STRAIGHT,)))),
      ('7 Huge 22 psi, E85, strong seals/housings',kit('13B-REW','Huge',22,V=20,cc=2*1000+2*2000,pump=900,fuel='E85',tqr=480,cold=cold(3,out=2.5,thr=3),ex=exh(3.5,dev=(STRAIGHT,)),turbo=turbo(90,3.6,AR=.82,brg=.92,gate=60))),
      ('8 same, 30 psi',kit('13B-REW','Huge',30,V=20,cc=9000,pump=900,fuel='E85',tqr=480,cold=cold(3,out=2.5,thr=3),ex=exh(3.5,dev=(STRAIGHT,)),turbo=turbo(90,3.6,AR=.82,brg=.92,gate=60)))])
    h=kit('13B-REW','Huge',30,V=20,cold=cold(3,out=2.5,thr=3),ex=exh(3.5,dev=(STRAIGHT,)),turbo=turbo(90,3.6,AR=.82,brg=.92,gate=60))
    print('    Huge on 13B, rpm reaching 12/22/30 psi:',[next((r for r in range(2000,8001,50) if point('13B-REW',h,r)['boost']>=q),None) for q in(12,22,29.9)])
    lad('S2000 F20C','F20C',[('stock',mk('F20C')),('Medium 8 psi, stock fuel',kit('F20C','Medium',8,cc=1400,pump=150)),('Medium 8 psi, 4x750cc, 255 L/h',kit('F20C','Medium',8,cc=3000,pump=255)),
      ('Medium 16 psi E85, CR 9, forged',kit('F20C','Medium',16,cc=4*1300,pump=450,fuel='E85',cr=9,tqr=416)),('Large 16 psi E85, CR 9, forged',kit('F20C','Large',16,cc=4*1300,pump=450,fuel='E85',cr=9,tqr=416))])
    pd=dict(kind='pd',D=1.7,pd_eff=.6,turbo=turbo(60,3),cold=cold(3,.5,1,3,3),Q=(.9,)*2,cc=6*440,pump=255)
    lad('Ranger 4.0 V6','Ranger 4.0',[('stock',mk('Ranger 4.0')),('Roots 1.7 L x1.2, no intercooler',mk('Ranger 4.0',**pd,relief=6,r=1.2,V=0)),('Roots x1.2, 8 L intercooler',mk('Ranger 4.0',**pd,relief=6,r=1.2,V=8)),('Roots x1.4, 8 L intercooler',mk('Ranger 4.0',**pd,relief=8,r=1.4,V=8)),
      ('Centrifugal 7 psi at redline, 8 L',mk('Ranger 4.0',**(pd|dict(kind='cent',pred=7,turbo=turbo(48,2.8))),V=8))])
    c=pull('Ranger 4.0',mk('Ranger 4.0',**pd,r=1.2,V=8)); z=summ(c)
    print('    Roots x1.2 with NO relief valve, boost by rpm:',[(p['rpm'],round(p['boost'],1)) for p in c if p['rpm']%500==0]); check('blower boost stays roughly level without a relief valve',z['maxb']<1.5*z['pk']['boost'],f"{z['pk']['boost']:.1f} psi at peak power, {z['maxb']:.1f} max")
    print('  Max safe on 93:')
    for l,e,b in(('RX-7 Large, 93 octane','13B-REW',kit('13B-REW','Large',15,V=14,cc=4000,pump=450)),('S2000 Medium 4x750cc','F20C',kit('F20C','Medium',8,cc=3000,pump=255)),('2JZ-GTE Large','2JZ-GTE',kit('2JZ-GTE','Large',18,cc=6*1000,pump=600))):
        p,w=safe(e,b,step=200); z=summ(pull(e,b|{'set':p})); print(f"    {l}: {p:.1f} psi, {z['hp']:.0f} hp, stopped by {w}")
    print('\nJ. STABILITY'); bad=0; mx=0; n=0
    for e in('F20C','13B-REW','D16Y8','2JZ-GTE'):
        for W in(20,48,120):
            for p in(3,20,40):
                for V in(0,3,30):
                    for d in(1.5,5):
                        for r in(1500,4500,E[e][5]):
                            q=point(e,kit(e,'Medium',p,turbo=turbo(W,3.8,gate=32),V=V,cold=cold(d),ex=exh(d)),r); n+=1; mx=max(mx,q['iters']); bad+=not(math.isfinite(q['hp']) and q['x']<=1.0001 and q['pr']<=3.801 and q['iters']<60)
    check(f'{n} extreme combinations finite, within turbo limits, converged',bad==0,f'{bad} bad, most loops {mx}')
    print(f"\n{len(FAILS)} FAILED"); [print('  -',q) for q in FAILS]; print(f'{time.time()-t0:.1f} s')
if __name__=='__main__': main()
