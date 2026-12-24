from flat25 import *
import law,sys,math
from shapely.geometry import Polygon,box
S='contrate-wheel'
def test(v={}):
    f=parts(S,v); m,Z,l=f['module'],f['teeth'],f['leaves']; bad=[]
    T=Polygon(f['tooth']()); P=Polygon(f['clock_pinion_outline'](l,m,f['MANY']))
    if not (T.is_valid and P.is_valid): return ['invalid']
    worst={}
    for name,R in (('in',f['PITCH']-f['face']/2),('mid',f['PITCH']),('out',f['PITCH']+f['face']/2)):
        w=0;near=9
        for k in range(24):
            a=2*math.pi/Z*k/24
            row=law.unary_union([law.affinity.translate(T,R*math.sin(a+2*math.pi*j/Z),0) for j in range(-3,4)])
            q=law.affinity.translate(law.affinity.rotate(P,-90+180/l+math.degrees(a)*Z/l,origin=(0,0)),0,m*l/2)
            w=max(w,row.intersection(q).area); near=min(near,row.distance(q))
        worst[name]=(round(w,4),round(near,3))
        if w>.004*m*m: bad.append((name,w))
    return bad if v or bad else worst
print(test(),test(dict(teeth=64,module=1.4,face=5,leaves=7,arbor_dia=3)))
n=0
for v in samples(S,60,int(sys.argv[1])):
    b=test(v)
    if b: n+=1; print(b,v)
print('bad',n)
