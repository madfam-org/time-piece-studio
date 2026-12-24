from flat25 import *
import sys
from t_chro import at_level, rot, area, SCR
S='chime-works'
WANT=[(0,1,2,3),(2,0,1,3),(2,1,0,2),(0,2,1,3),(3,1,0,2)]
def turn(f,g,row,step=1.0):
    """-> [(barrel angle, hammer angle)] over one turn, and the angles at which it falls."""
    z=row*f['rows']+f['T']/2; b=at_level(g['chime_barrel'],z); h=at_level(g['chime_hammer'],f['T']/2); P=f['POST']; q=0.0; top=0; out=[]; blows=[]
    near=sbox(.8*f['B'],-1.0*f['B'],1.5*f['B'],1.0*f['B'])
    for k in range(int(368/step)):
        w=-k*step; r=rot(b,w).intersection(near); hit=lambda q: area(rot(h,q,P),r)>1e-3
        while hit(q) and q<30: q+=.1
        if q>=30: return out,['jam',k]
        while q>0 and not hit(max(0,q-.1)): q=max(0,q-.1)
        top=max(top,q)
        if top>4 and q<.3*top: blows.append(k*step); top=0
        out.append((w,q))
    return out,blows
def test(v={},draw=None):
    f=parts(S,v); g={n:f[n]() for n in ('chime_barrel','chime_hammer','quarter_wheel')}; bad=clashes(g); fall={}
    if draw: show(g,SCR+draw+'.png',1200)
    for row in range(4):
        _,b=turn(f,g,row)
        if 'jam' in b: bad.append((row,b)); continue
        for a in b: fall[a]=row
    seq=[fall[a] for a in sorted(fall)]; want=[n for p in WANT for n in p]
    if seq!=want: bad.append(('tune',seq))
    else:
        a=sorted(fall); d=[y-x for x,y in zip(a,a[1:])]
        if max(abs(x-round(x/14.4)*14.4) for x in d)>2: bad.append(('beat',[round(x) for x in d]))
    if f['rows']-1.7*f['T']<.5: bad.append('heads')
    return bad[:6]
if __name__=='__main__':
    print(test({},'k'))
    if len(sys.argv)>1:
        n=0
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b,v)
        print('bad',n)
