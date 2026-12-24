from flat25 import *
import sys, numpy as np
from t_chro import at_level, rot, area, SCR
S='alarm-works'
def free(f,g,w,lo,hi,step=.25):
    """The hammer angles at which its pins stand clear of the wheel."""
    return [a for a in np.arange(lo,hi,step) if area(rot(g['pins'],a,f['HAMMER']),rot(g['wheel'],w,f['WHEEL']))<1e-3]
def test(v={},draw=None):
    f=parts(S,v); g={n:f[n]() for n in ('set_disc','hour_ring','alarm_wheel','alarm_hammer')}; bad=clashes(g); T,LV=f['T'],f['LEVEL']
    if draw: show(g,SCR+draw+'.png',1200)
    h=dict(wheel=at_level(g['alarm_wheel'],T/2-LV),pins=at_level(g['alarm_hammer'],T/2-LV)); arm=at_level(g['alarm_hammer'],T/2); p=360/f['PARAMS']['teeth'] if 'PARAMS' in f else f['PITCH']
    # the wheel turns clockwise or not: here it turns by -w; follow the hammer
    a=0.0; path=[]; n=80
    for k in range(4*n):
        w=-p*k/n; i=a
        hits=lambda x: area(rot(h['pins'],x,f['HAMMER']),rot(h['wheel'],w,f['WHEEL']))>1e-3
        if hits(a):
            for d in np.arange(.1,20,.1):
                ok=[x for x in (a+d,a-d) if not hits(x)]
                if ok: a=ok[0]; break
            else: bad.append(('jam',k)); break
        path.append(a)
    if len(path)==4*n:
        q=path[n:]; bad+= [] if max(q)-min(q)>4 else [('swing',round(max(q)-min(q),1))]
        # with the hammer held by the stop it can only go one way: the wheel must stand within one tooth
        lim=-min(q); 
        stopped=0; a=0.0; s=None
        for k in range(3*n):
            w=-p*k/n; cand=[x for x in np.arange(0.0,20,.2) if area(rot(h['pins'],x,f['HAMMER']),rot(h['wheel'],w,f['WHEEL']))<1e-3 and abs(x-a)<1.0]
            if not cand: s=k/n; break
            a=min(cand,key=lambda x:abs(x-a))
        if s is None: bad.append(('stop does not hold',))
        if draw: print('swing',round(min(q),1),round(max(q),1),'held after',s)
    return bad[:5]
if __name__=='__main__':
    print(test({},'k')); print(test(dict(disc_dia=26,drop=1,teeth=13,hammer_len=26,thickness=1.4,gap=.4,post_dia=2,play=.1),'k2'))
    for t in (11,21): print(t,test(dict(teeth=t)))
    n=0
    if len(sys.argv)>1:
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b,v)
        print('bad',n)
