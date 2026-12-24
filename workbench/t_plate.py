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
    away=lambda q,w,r: math.hypot(q[0]-A[w][0],q[1]-A[w][1])<r
    for i,ft in enumerate(f['FEET']+[f['FOOT']]):
        g=unary_union([Point(*f['beside'](ft,s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull
        bad+=[f'foot {i} {w}' for w in R if g.intersects(P(A[w],R[w]))]
        if i<3 and g.intersects(unary_union([Point(*f['beside'](f['FOOT'],s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull): bad.append(f'foot {i} on the cock foot')
        if any(g.intersects(unary_union([Point(*f['beside'](o,s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull) for o in f['FEET'][i+1:]): bad.append(f'foot {i} on another')
    H=[(A[k],f['pivot_dia'] if k in('third','fourth') else f['jewel_dia'] if k in('escape','lever','balance') else 2.2*f['pivot_dia']) for k in A if k!='centre']+[((0,0),f['pivot_dia'])]
    c=.55*f['CLICK_ARM']
    if any(math.hypot(q[0]-h[0],q[1]-h[1])<(d_+c)/2+.8 for q in(f['CLICK'],f['CLICK_FOOT']) for h,d_ in H): bad.append('click on a hole')
    if any(math.hypot(f['MINUTE'][0]-h[0],f['MINUTE'][1]-h[1])<(d_+f['post_dia'])/2+.8 for h,d_ in H+[(F,.8*f['screw_dia'])]): bad.append('minute post on a hole')
    if math.hypot(*f['MINUTE'])>f['RADIUS']-f['post_dia']: bad.append('minute post outside')
    if f['FOLDED'] is None: bad.append('fallback')
    if draw:
        g=[(P((0,0),f['RADIUS']),(225,228,232,255))]+[(P(A[k],R[k]),(201,162,74,90)) for k in R]+[(P(A[k],ax),(60,60,70,255)) for k in A]
        g+=[(unary_union([Point(*f['beside'](ft,s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull,(90,120,200,160)) for ft in f['FEET']+[f['FOOT']]]+[(P(F,4),(200,60,60,255)),(P(f['CLICK'],3),(20,120,60,255)),(P(f['CLICK_FOOT'],3),(20,160,160,255)),(P(f['MINUTE'],3),(160,20,160,255))]
        picture(g,'/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/v.png',700); print(round(f['RADIUS'],1))
    return bad
if __name__=='__main__':
    print(test({'lever_bend':float(sys.argv[2]) if len(sys.argv)>2 else 0},True)); c=Counter(); n=0
    for v in samples(S,int(sys.argv[1]),4):
        b=test(v); c.update(b or ['ok'])
    print(c)
