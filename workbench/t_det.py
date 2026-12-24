from law import *
from collections import Counter
import sys
S_='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def model(f):
    n=f['teeth']; one=rot(poly(f['tooth_points']()),90-180/n); W=unary_union([rot(one,360*k/n) for k in range(n)])
    piv=(f['SPAN'],f['LINE']+f['bar']/2); a=math.radians(f['AT']); R=f['R']
    place=lambda g: affinity.translate(rot(g,-f['AT']),R*math.sin(a),R*math.cos(a))
    stone=poly(f['stone_points']()); bar=unary_union([poly(f['bar_points']()),poly(f['strip_points']())])
    roll=Point(0,0).buffer(f['F'],64).difference(poly(f['notch_points']())); jewel=poly(f['pallet_points']())
    C=(0,f['CENTRE']); up=lambda g,q: affinity.translate(rot(g,q),*C)
    # turn of the detent (degrees, away from the wheel) that lets the small pallet stand at q
    L=f['LINE']; fat=poly([(-f['END']-f['OVER'],L-f['strip']),(0,L-f['strip']),(0,L+.6*f['S']),(-f['END']-f['OVER'],L+.6*f['S'])])
    def lift(q):
        j=up(jewel,q); d=0.0
        while d<8 and place(rot(fat,-d,piv)).intersection(j).area>1e-3: d+=.02
        return d
    return W,place,stone,roll,lift,up,piv,jewel,bar
def drive(f,A,n):
    """[(turn of the staff, turn of the detent)] over one swing: it lifts only on the way there."""
    m=model(f); lift=m[4]; seq=swing(A,n); out=[]
    for i,q in enumerate(seq): out.append((q,lift(q) if i<=n and abs(q)<40 else 0.0))
    return m,out
def test(v={},draw=None,A=100,n=200):
    f=family('detent-escapement',v); (W,place,stone,roll,lift,up,piv,jewel,bar),seq=drive(f,A,n); p=360/f['teeth']
    stops=[ (lambda q,d: unary_union([place(rot(stone,-d,piv)),up(roll,q)]))(q,d) for q,d in seq]
    if W.intersection(stops[0]).area>5e-3: return ['rest %.3f'%W.intersection(stops[0]).area]
    a=0.0; t=[]
    for _ in range(2):
        t=[]
        for (q,d),s in zip(seq,stops):
            a=advance(W,s,a,step=.1,back=2.0,far=30)
            if a is None: return ['jam %.0f'%q]
            t.append((q,a,d))
    turn=t[-1][1]-t[0][1]; m=[]
    if abs(turn-p)>.03*p: m.append('turn')
    push=[q for (q,x,_),(_,y,_) in zip(t,t[1:]) if .02<y-x<1.4]
    if draw:
        print(round(turn,2),p,'lift',round(max(d for *_,d in t),2),'push',round(min(push),1),round(max(push),1),[(round(q,1),round(b-x,2)) for (q,x,_),(_,b,_) in zip(t,t[1:]) if b-x>1.0],{k:round(f[k],2) for k in('CENTRE','MEET','AT','ASIDE','LINE','END','OVER')})
        for i,nm in ((n//2,'a'),(int(n*.62),'b')):
            q,a,d=t[i]; Z=Point(8,f['R']).buffer(62)
            picture([(rot(W,-a).intersection(Z),(201,162,74,255)),(up(roll,q),(120,140,170,150)),(up(jewel,q),(170,60,50,255)),(place(rot(bar,-d,piv)),(90,110,150,255)),(place(rot(stone,-d,piv)),(170,60,50,255))],S_+f'de{nm}.png')
    if not push or max(push)-min(push)<15: m.append('push')
    return m
if __name__=='__main__':
    print(test({},1)); c=Counter()
    for v in samples('detent-escapement',int(sys.argv[1]),3):
        m=test(v,n=110); c.update(m or ['ok'])
        if m and sum(c.values())-c['ok']<6: print(m,*[v[k] for k in ("teeth","outer_dia","drop","roller_dia","small_dia","lock","bar","blade","strip")])
    print(c)
