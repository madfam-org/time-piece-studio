from law import *
from collections import Counter
import sys
S='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def ring(p,n): return unary_union([affinity.rotate(p,360*k/n,origin=(0,0)) for k in range(n)])
def parts(f):
    n=f['teeth']; low=ring(poly(f['long_tooth_points']()),n); up=ring(poly(f['upright_points']()),n)
    rol=Point(0,0).buffer(f['Q'],48).difference(poly(f['notch_points']())); fin=poly(f['finger_points']()).union(Point(0,0).buffer(f['Q'],48))
    at=lambda q:[affinity.translate(affinity.rotate(x,q,origin=(0,0)),0,f['CENTRE']) for x in (rol,fin)]
    return [low,up],at
def test(v={},draw=None,A=110,n=90):
    f=family('duplex-escapement',v); W,at=parts(f); p=360/f['teeth']
    if touching(W,at(-90),0): return ['rest']
    t=cycle(W,at,swing(A,n),step=.1,back=4.0,far=40)
    if t is None: return ['jam']
    m=[]; turn=t[-1][1]-t[0][1]
    if draw:
        print(round(turn,2),p,jumps(t,.5),{k:round(f[k],2) for k in('CENTRE','NEAR','PUSH','FINGER','MEET','GO')})
        for i,name in ((0,'a'),(draw,'b')):
            q,a=t[i]; Z=Point(0,f['CENTRE']).buffer(30); s=at(q)
            picture([(affinity.rotate(W[0],-a,origin=(0,0)).intersection(Z),(201,162,74,255)),(affinity.rotate(W[1],-a,origin=(0,0)).intersection(Z),(160,110,40,255)),(s[1],(120,140,170,200)),(s[0],(90,110,150,255))],S+f'dx{name}.png')
    if abs(turn-p)>.05*p: m.append('turn')
    # push: turn of the staff over which the wheel moves steadily with the finger
    push=sum(b[0]-a[0] for a,b in zip(t,t[1:]) if b[0]>a[0] and .02<b[1]-a[1]<2 and a[0]>f['GO'])
    if push<15: m.append('push')
    return m
if __name__=='__main__':
    print(test({},62)); c=Counter()
    for v in samples('duplex-escapement',int(sys.argv[1]),3):
        m=test(v); c.update(m or ['ok'])
        if m and sum(c.values())-c['ok']<5: print(m,{k:x for k,x in v.items() if k in('teeth','outer_dia','impulse_dia','roller_dia','notch','drop','finger_width')})
    print(c)
