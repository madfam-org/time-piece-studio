from flat25 import *
import sys
S='retrograde-display'; N=('retro_snail','retro_lever','retro_pinion','retro_spring','retro_scale')
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
def test(v={},draw=False):
    f=parts(S,v); at={k:f[k]() for k in N}
    if draw: show(at,SCR+'v.png')
    bad=clashes(at); T=f['thickness']/2; sn,le,pi=(level(at[k],T) for k in N[:3]); sw=f['SWING']; W=f['WAIT']; K=f['PIVOT']; H=f['HAND']; low=9
    for i in range(41):                                 # the lever falls on the snail: where does it rest?
        t=i/41; c=rot(sn,-360*t); hit=lambda a: c.intersection(rot(le,a,K)).area>2e-3
        lo,hi=-3.0,sw+6
        if hit(hi): bad.append(('snail reaches lever',round(t,2))); break
        # highest angle that still touches
        a=hi
        while a>lo and not hit(a): a-=.25
        x,y=a,a+.25
        for _ in range(7):
            m=(x+y)/2
            if hit(m): x=m
            else: y=m
        want=sw*t if t<1-W else None
        if want is not None and abs(y-want)>.02*sw+.15: bad.append(('hand off by',round((y-want)/sw,3),'at',round(t,2))); break
        q=rot(pi,-sw*t*f['rack_teeth']/f['pinion_teeth'],H).intersection(rot(le,sw*t,K)).area
        if q>.02: bad.append(('teeth',round(q,2),round(t,2))); break
    end=rot(sn,-360*(1-W*.1)); 
    if end.intersection(le).area>.02: bad.append(('does not fall home',round(end.intersection(le).area,2)))
    for t in (0,.5,1): 
        for o in ('retro_scale',): 
            if common(L25([(rot(p,sw*t,K),a,b) for p,a,b in at['retro_lever'].l]),at[o])>.02: bad.append((o,t))
        if rot(le,sw*t,K).intersection(rot(sn,-360*min(t,1-W))).area>.05: bad.append(('lever body on snail',t))
    return bad
if __name__=='__main__':
    print(test({},True)); print(test(dict(span=180,divisions=60,rack_teeth=96,module=1.2))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: n+=1; print(b[:4],{k:v[k] for k in ('span','module','pinion_teeth','rack_teeth','arm','low_dia','nose','bore','blade','screw_dia','scale_dia')})
    print('bad',n)
