from law import *
import sys
from collections import Counter
S='movement-plates'
def test(v={},draw=False):
    f=family(S,v); m=f['module']; P=lambda p,r: Point(*p).buffer(r)
    A={k:f[k.upper()] for k in ('barrel','centre','third','fourth','escape','lever','balance')}
    R={'barrel':m*(.5*f['barrel_teeth']+1),'centre':m*(.5*f['centre_teeth']+1),'third':m*(.5*f['third_teeth']+1),'fourth':m*(.5*f['fourth_teeth']+1),'escape':.87*f['lever_distance'],'balance':f['balance_dia']/2}
    ax=f['pivot_dia']/2+.6*m; d=lambda a,b: math.hypot(A[a][0]-A[b][0],A[a][1]-A[b][1])
    mesh=[('barrel','centre'),('centre','third'),('third','fourth'),('fourth','escape')]
    bad=[f'{w} over {o}' for w in R for o in A if o!=w and (w,o) not in mesh and (o,w) not in mesh and {w,o}!={'escape','lever'} and d(w,o)<R[w]+ax]
    if d('barrel','balance')<R['barrel']+R['balance']: bad.append('balance on barrel')
    F=f['LEVER_FEET'][0]
    for w in ('escape','fourth'):
        if math.hypot(F[0]-A[w][0],F[1]-A[w][1])<R[w]+1.1*f['screw_dia']: bad.append('lever foot '+w)
    if draw:
        g=[(P((0,0),f['RADIUS']),(225,228,232,255))]+[(P(A[k],R[k]),(201,162,74,90)) for k in R]+[(P(A[k],ax),(60,60,70,255)) for k in A]
        g+=[(unary_union([Point(*f['beside'](ft,s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull,(90,120,200,160)) for ft in f['FEET']+[f['FOOT']]]+[(P(F,4),(200,60,60,255))]
        picture(g,'/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/v.png',700); print(round(f['RADIUS'],1))
    return bad
if __name__=='__main__':
    print(test({},True)); c=Counter(); n=0
    for v in samples(S,int(sys.argv[1]),4):
        b=test(v); c.update(b or ['ok'])
    print(c)
