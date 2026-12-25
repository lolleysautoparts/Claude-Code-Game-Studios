# PROTOTYPE - NOT FOR PRODUCTION
# Question: can one simple model give believable power for stock, turbo, supercharged and re-piped engines?
# Date: 2026-12-25
"""Prototype engine/boost/piping model. SI inside, hp/lb-ft/psi at the edges."""
import json,math,pathlib
HEAT=2.99e6      # J released per kg air (oxygen-limited, rich mixture)
CP,R,P0,T0=1005.,287.,101325.,298.
PSI=6894.76
def fmep(r,k=1.): n=r/1000; return (.97+.15*n+.03*n*n)*1e5*k
def eta(cr,boost): return .82*(1-cr**-.3)*(1-.06*min(1,boost/(10*PSI)))
# (litres per 2 revs, CR, stock boost psi, (hp,rpm), (lbft,rpm), redline)
E={k:(v['displacement_l'],v['compression'],v['stock_boost_psi'],tuple(v['hp']),tuple(v['torque_lbft']),v['redline'])
   for k,v in json.load(open(pathlib.Path(__file__).with_name('engines.json'))).items() if k!='_schema'}
def bmep(tq_lbft,L): return tq_lbft*1.35582*4*math.pi/(L*1e-3)
def pipe_drop(m,rho,d_in,length_ft,bends):
    """Darcy loss: friction plus .3 dynamic head per 90-degree bend, Pa"""
    d=d_in*.0254; v=m/(rho*math.pi*d*d/4)
    return (.02*length_ft*.3048/d+.3*bends)*.5*rho*v*v
def charge(boost,kind,ic=.7,ceff=None):
    ceff=ceff or {'turbo':.72,'super':.60}[kind]
    pr=(P0+boost)/P0; dT=T0*(pr**.286-1)/ceff
    return T0+dT*(1-ic),dT
def ve_at(e,rpm):
    L,cr,b,(hp,rh),(tq,rt),red=E[e]
    def need(t,r):
        T,_=charge(b*PSI,'turbo') if b else (T0,0)
        rho=(P0+b*PSI)/(R*T)
        return (bmep(t,L)+fmep(r))/(rho*HEAT*eta(cr,b*PSI))
    vt=need(tq,rt); vh=need(hp*5252/rh,rh)
    if rpm<=rt: x=(rt-rpm)/rt; return vt*(1-.12*x-.35*x*x)
    if rpm<=rh: return vt+(vh-vt)*(rpm-rt)/(rh-rt)
    return vh*(1-1.6*((rpm-rh)/rh))
def run(e,rpm,boost=None,kind=None,ic=.7,cold=(2.5,8,4),exh=None,cr=None,spool=3000):
    L,c0,b0,*_=E[e]; cr=cr or c0
    if boost is None: boost=b0
    kind=kind or ('turbo' if boost else None)
    boost*=min(1,(rpm/spool)**2) if kind=='turbo' else 1; bp=boost*PSI; ve=ve_at(e,rpm); vol=L*1e-3*rpm/120
    drop=exdrop=0; m=0
    for _ in range(12):
        T,dT=charge(bp+drop,kind,ic) if kind else (T0,0)
        rho=(P0+bp)/(R*T); m=ve*vol*rho
        if exh:
            exdrop=pipe_drop(m*1.08,.45,*exh)
            m*=1-.25*exdrop/P0
        if kind: drop=pipe_drop(m,rho,*cold)
    torque=(ve*rho*HEAT*eta(cr,bp)*(1-.25*exdrop/P0)-fmep(rpm)-exdrop)*L*1e-3/(4*math.pi)
    if kind=='super': torque-=m*CP*dT/.95/(rpm*math.pi/30)
    lbft=torque/1.35582
    knock=(T/T0)*((P0+bp)/P0)**.28*(cr/9)**.45
    return dict(hp=lbft*rpm/5252,tq=lbft,air=m*132.277,T=T-273.15,drop=drop/PSI,ex=exdrop/PSI,knock=knock,ve=ve)
def peak(e,**k):
    red=E[e][5]; rs=[run(e,r,**k)|{'rpm':r} for r in range(1500,red+1,100)]
    return max(rs,key=lambda x:x['hp']),max(rs,key=lambda x:x['tq'])
if __name__=='__main__':
    print('STOCK model peak vs factory; VE = what the fit needed; hp per lb/min')
    for e in E:
        h,t=peak(e); f=E[e]
        print(f"{e:11} {h['hp']:4.0f}@{h['rpm']} (factory {f[3][0]}@{f[3][1]})  {t['tq']:4.0f} lb-ft@{t['rpm']} ({f[4][0]}@{f[4][1]}) VE {h['ve']:.2f}/{t['ve']:.2f} hp/lbmin {h['hp']/h['air']:.1f} knock {max(run(e,r)['knock'] for r in range(1500,f[5],250)):.2f}")
    print('\nHELD-OUT: predict turbo 2JZ-GTE from the non-turbo 2JZ-GE (cr 8.5, 11 psi)')
    h,t=peak('2JZ-GE',boost=11,kind='turbo',cr=8.5); print(f"  {h['hp']:.0f} hp, {t['tq']:.0f} lb-ft vs real 320/315")
    print('\nBUILDS')
    for lab,e,k in [('F20C 8psi turbo IC','F20C',dict(boost=8,kind='turbo')),('F20C 8psi turbo no IC','F20C',dict(boost=8,kind='turbo',ic=0)),('F20C 8psi supercharger','F20C',dict(boost=8,kind='super')),('F20C 18psi turbo','F20C',dict(boost=18,kind='turbo')),('D16Y8 8psi turbo','D16Y8',dict(boost=8,kind='turbo')),('Ranger4.0 6psi super','Ranger 4.0',dict(boost=6,kind='super')),('2JZ-GTE 18psi','2JZ-GTE',dict(boost=18)),('2JZ-GTE 25psi','2JZ-GTE',dict(boost=25)),('13B 15psi','13B-REW',dict(boost=15))]:
        h,t=peak(e,**k); print(f"{lab:24} {h['hp']:4.0f} hp {t['tq']:4.0f} lb-ft air {h['air']:.0f} hp/lbmin {h['hp']/h['air']:.1f} T {h['T']:.0f}C knock {h['knock']:.2f} pipeloss {h['drop']:.2f}psi")
    print('\nPIPING on 2JZ-GTE 18psi: intercooler pipe dia/len/bends, exhaust dia')
    for c,x in [((2.0,10,8),(2.5,14,6)),((2.5,8,4),(3.0,12,4)),((3.0,6,3),(3.5,10,3))]:
        h,_=peak('2JZ-GTE',boost=18,cold=c,exh=x); print(c,x,f"{h['hp']:.0f} hp, cold loss {h['drop']:.2f} psi, exhaust back-pressure {h['ex']:.2f} psi")

    print('\nTURBO SIZE on F20C, 12 psi: torque by rpm')
    for n,sp in (('small',2800),('large',5000)): print(n,[round(run('F20C',r,boost=12,kind='turbo',spool=sp)['tq']) for r in range(2000,8801,1000)])
    # invariants
    a=[peak('2JZ-GTE',boost=b)[0]['hp'] for b in range(5,30,5)]; assert a==sorted(a)
    a=[peak('2JZ-GTE',boost=18,exh=(d/2,12,4))[0]['hp'] for d in range(4,9)]; assert a==sorted(a)
    a=[peak('2JZ-GTE',boost=18,cold=(2.5,8,n))[0]['hp'] for n in range(2,12,2)]; assert a==sorted(a,reverse=True)
    print('checks ok: more boost = more power, wider exhaust = more, extra bends = less')
