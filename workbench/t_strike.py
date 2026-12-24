from flat25 import *
import sys
from t_chro import at_level, rot, area, about, SCR
S='striking-works'; sp=lambda s,o,a: s.translate((-o[0],-o[1],0)).at(o[0],o[1],a)
NAMES=('hour_snail','strike_rack','rack_hook','gathering_pallet','pin_wheel','strike_hammer','fly')
def strike(f,g,hour,keep=False):
    """Let the rack fall for an hour and gather it. -> (blows, [(rack, hook, pallet)])"""
    T,LV,P,H,G=f['T'],f['LEVEL'],f['POST'],f['HOOK_POST'],f['PALLET']; st=f['TOOTH']
    ra=at_level(g['strike_rack'],T/2); up=at_level(g['strike_rack'],LV+T*.75); ho=at_level(g['rack_hook'],T/2); lo=at_level(g['gathering_pallet'],T/2); hi=at_level(g['gathering_pallet'],LV+T*.75)
    sn=rot(at_level(g['hour_snail'],T/2),-30.0*(hour-12)); r=0.0
    while area(rot(ra,-(r+.05*st),P),sn)<1e-3 and r<14*st: r+=.05*st
    fell=r/st; r=-r; h=0.0; d=st/40; out=[]; w=0.0; turns=0
    def hook(h):       # the lowest place of the hook over the rack
        q=rot(ra,r,P); h+=.0
        while area(q,rot(ho,h,H))>1e-3 and h<20: h+=.05
        while h>-.5 and area(q,rot(ho,h-.05,H))<1e-3: h-=.05
        return h
    h=hook(0.0)
    step=3.0
    while w<360*(hour+1.5):
        if area(rot(hi,-(w+step),G),rot(up,r,P))>1e-3 and w>200: break          # stopped by the pin
        w+=step; p=rot(lo,-w,G); k=0
        while area(p,rot(ra,r,P))>1e-3 and k<160: r+=d; k+=1
        if k==160: return ('jam',round(w),round(r/st,2)),out
        h=hook(h)
        while area(rot(ra,r-d,P),p)<1e-3 and area(rot(ra,r-d,P),rot(ho,h,H))<1e-3 and area(rot(ra,r-d,P),sn)<1e-3: r-=d
        h=hook(h)
        if keep: out.append((r,h,w))
    return (round(w/360,2),round(fell,2),round(r/st,2),round(h,2)),out
def test(v={},draw=None,hours=(1,2,7,12)):
    f=parts(S,v); g={n:f[n]() for n in NAMES if n!='fly'}; bad=[]; T,LV=f['T'],f['LEVEL']
    for k,q in {**g,'count_wheel':f['count_wheel'](),'count_lever':f['count_lever']()}.items():
        for z in {(a+b)/2 for _,a,b in q.l}:
            if at_level(q,z).geom_type!='Polygon' and not (k=='pin_wheel' and z>-LV+T) and k!='strike_rack': bad.append(('pieces',k,round(z,2))); break
    bad+=clashes(g)
    if draw: show(g,SCR+draw+'0.png',1300)
    for h in hours:
        (n,*x),_=strike(f,g,h)
        if n=='jam': bad.append(('jam',h,x)); continue
        if abs(n-h)>.12: bad.append(('blows',h,n,x))
    # count wheel
    c=f['count_wheel'](); l=f['count_lever'](); b=clashes(dict(c=c,l=l)); bad+=[('count',)+x for x in b]
    if draw: show(dict(c=c,l=l),SCR+draw+'1.png',900)
    cw=at_level(c,T/2); le=at_level(l,T/2); P=f['COUNT_POST']; N=f['BLOWS']; falls=[]
    for i in range(1,N+1):
        if area(rot(cw,-360*i/N),le)<1e-3: falls.append(i)
    if falls!=f['rests']()[1:]+[N]: bad.append(('count wheel',falls))
    # the hammer: each pin lifts and lets go
    pw=at_level(g['pin_wheel'],T/2); ha=at_level(g['strike_hammer'],T/2); W,H=f['WHEEL'],f['HAMMER']; lift=0.0; top=0; low=[]
    for i in range(0,91):
        q=rot(pw,-360/v.get('pins',8)*i/90*1.0,W); 
        while area(q,rot(ha,lift,H))>1e-3 and lift<40: lift+=.1
        while lift>0 and area(q,rot(ha,lift-.1,H))<1e-3: lift-=.1
        top=max(top,lift); low.append(lift)
    if lift>=39 or top<5 or min(low[45:])>.2: bad.append(('hammer',round(top,1),round(min(low[45:]),1)))
    return bad[:6]
if __name__=='__main__':
    print(test({},'k')); print(test(dict(halves=1))); print(test(dict(snail_dia=74,thickness=2,gap=.5,post_dia=2.4,play=.15,bell_dia=60,bell_wall=1.6))); n=0
    if len(sys.argv)>1:
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b,v)
        print('bad',n)
