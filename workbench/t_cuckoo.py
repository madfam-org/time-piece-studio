from flat25 import *
import sys
from t_chro import at_level, rot, area, SCR
S='cuckoo-works'
def turn(f,g,front=True,step=1.0):
    """-> [(wheel angle, lever angle)] over one turn, and the angles at which the lever falls. The rear lever is the front one, moved back."""
    z=f['SIDE'] if front else -f['SIDE']; w=at_level(g['call_wheel'],z); l=at_level(g['call_lever'],f['SIDE']); P=f['LEVER']; q=0.0; top=0; out=[]; falls=[]
    for k in range(int(361/step)):
        r=rot(w,k*step); hit=lambda q: area(rot(l,-q,P),r)>1e-3
        while hit(q) and q<40: q+=.1
        if q>=40: return out,['jam',k]
        while q>0 and not hit(max(0,q-.1)): q=max(0,q-.1)
        top=max(top,q)
        if top>2 and q<.2*top: falls.append((k*step,round(top,1))); top=0
        out.append((k*step,q))
    return out,falls
def test(v={},draw=None):
    f=parts(S,v); g={n:f[n]() for n in ('call_wheel','call_lever')}; bad=clashes(g); n=v.get('pins',4); t=[]
    if draw: show(g,SCR+draw+'.png',1000)
    for side in (True,False):
        o,b=turn(f,g,side)
        if 'jam' in b: bad.append((side,b)); continue
        b=[x for x in b if x[0]<360]
        if len(b)!=n: bad.append(('calls',side,len(b),b))
        t.append([x[0] for x in b]); want=math.degrees(math.atan2(f['LIFT'],f['LEVER'][0]-f['TAIL']))
        if b and abs(b[0][1]-want)>1.2: bad.append(('lift',b[0][1],round(want,1)))
    if len(t)==2 and t[0] and t[1]:
        d=[min((y-x)%360 for x in t[0]) for y in t[1]]
        if any(abs(x-360/n*f['LATE'])>3 for x in d): bad.append(('second call',d))
        for q in (turn(f,g,True)[0],turn(f,g,False)[0]):
            if q[0][1]>.1 or q[360][1]>.1: bad.append(('not at rest',q[0]))
    # lids: how long they stay down before the next lift
    return bad[:6]
if __name__=='__main__':
    print(test({},'k'))
    if len(sys.argv)>1:
        n=0
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b,v)
        print('bad',n)
