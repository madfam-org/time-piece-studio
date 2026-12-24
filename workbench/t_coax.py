from law import *
from collections import Counter
import sys
S_='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def model(f):
    n=f['teeth']; p=f['PITCH']; first=90+p/4
    W=[unary_union([rot(poly(f['large_tooth']()),first+p*k) for k in range(n)]),unary_union([rot(poly(f['small_tooth']()),first+p*(k+.5)) for k in range(n)])]
    st=unary_union([poly(f['stone_points'](s)) for s in (-1,1)]); pal=poly(f['pallet_points']())
    ro=Point(0,0).buffer(f['F'],64).difference(poly(f['notch_points']())); k=f['fork_sizes'](f['FORK']); A=f['HALF']
    lev=lambda g,th: affinity.translate(rot(g,f['TILT']+th),*f['PIVOT'])
    mid=math.degrees(math.atan2(f['PIVOT'][1]-f['CENTRE'],f['PIVOT'][0]))+90      # roller turned so that its pin (drawn at -y) points at the lever
    def theta(q):
        if abs(q)>=f['balance_lift']/2: return -math.copysign(A,q)
        a=math.radians(q); return -math.degrees(math.atan2(k['reach']*math.sin(a),k['centre']-k['reach']*math.cos(a)))
    R_=lambda q: affinity.translate(rot(ro,q+mid),0,f['CENTRE'])
    return W,(lambda q:[unary_union([lev(st,theta(q)),R_(q)]),lev(pal,theta(q))]),theta,mid,lev,R_
def test(v={},draw=None,A=80,n=120):
    f=family('coaxial-escapement',v); W,at,theta,mid,lev,R_=model(f); seq=swing(A,n); p=f['PITCH']
    s=[at(q) for q in seq]
    if touching(W,s[0],0,.3): return ['rest %.2f'%sum(w.intersection(x).area for w,x in zip(W,s[0]))]
    a=0; 
    for _ in range(2):
        t=[]
        for q,x in zip(seq,s):
            a=advance(W,x,a,step=.1,back=2.5,far=40)
            if a is None: return ['jam %.0f'%q]
            t.append((q,a))
    turn=t[-1][1]-t[0][1]; m=[]
    if abs(turn-p)>.03*p: m.append('turn')
    d=[(q,b-a) for (q,a),(_,b) in zip(t,t[1:])]; h=len(d)//2
    p1=[q for q,x in d[:h] if .05<x<1.3]; p2=[q for q,x in d[h:] if .05<x<1.3]
    if draw:
        print(round(turn,2),p,'push',(round(min(p1),1),round(max(p1),1)) if p1 else 0,(round(max(p2),1),round(min(p2),1)) if p2 else 0,[(round(q,1),round(x,2)) for q,x in d if x>.9],{k:round(f[k],2) for k in('CENTRE','ARBOR','APART','TILT','SMALL','PALLET','MEET')},'len',round(f['FORK']['length'],1))
        ims=[]
        for i in draw:
            q,a=t[i]; x=at(q); picture([(rot(W[0],-a),(201,162,74,255)),(rot(W[1],-a),(160,110,40,255)),(R_(q),(120,140,170,150)),(lev(unary_union([poly(f['stone_points'](s)) for s in (-1,1)]),theta(q)),(170,60,50,255)),(x[1],(90,60,150,255))],S_+'c.png',620)
            from PIL import Image; ims.append(Image.open(S_+'c.png').copy())
        o=Image.new('RGB',(620*len(ims),620)); [o.paste(im,(620*j,0)) for j,im in enumerate(ims)]; o.save(S_+'v.png')
    if not p1 or max(p1)-min(p1)<15: m.append('push1')
    if not p2 or max(p2)-min(p2)<12: m.append('push2')
    return m
if __name__=='__main__':
    print(test({},[0,125 if len(sys.argv)<3 else int(sys.argv[2])])); c=Counter()
    for v in samples('coaxial-escapement',int(sys.argv[1]),int((sys.argv+[0,0,3])[3]) if len(sys.argv)>3 else 3):
        m=test(v,n=80); c.update(m or ['ok'])
        if m and sum(c.values())-c['ok']<6: print(m,*[f"{k}={v[k]}" for k in ("teeth","outer_dia","drop","swing","lock","roller_dia","balance_lift")])
    print(c)
