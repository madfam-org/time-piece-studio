from law import *
import sys
S='movement-plates'
def test(v={},draw=False):
    f=family(S,v); m=f['module']; P=lambda p,r: Point(*p).buffer(r)
    W={'barrel':P(f['BARREL'],.5*m*f['barrel_teeth']+m),'centre':P(f['CENTRE'],.5*m*f['centre_teeth']+m),'third':P(f['THIRD'],.5*m*f['third_teeth']+m),'fourth':P(f['FOURTH'],.5*m*f['fourth_teeth']+m),'escape':P(f['ESCAPE'],f['lever_distance']*.87),'balance':P(f['BALANCE'],f['balance_dia']/2)}
    plate=P(f['MIDDLE'],f['RADIUS']); bad=[k for k,g in W.items() if g.difference(plate).area>1]
    # a foot of a bridge must stand clear of every wheel
    for i,ft in enumerate(f['FEET']+[f['FOOT']]):
        b=unary_union([Point(*f['beside'](ft,s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull
        bad+= [f'foot{i}-{k}' for k,g in W.items() if g.intersection(b).area>.5]
    ax={k:Point(*f[k.upper()]).buffer(1.5*f['pivot_dia']+.5) for k in ('barrel','centre','third','fourth','escape','lever','balance')}
    ov=[(a,b) for a in ('escape','fourth','third') for b in ('balance',) if ax[a].intersects(W[b])]+[(a,'balance') for a in ('centre','lever','barrel') if ax[a].intersects(W['balance'])]
    if draw:
        g=[(plate,(225,228,232,255))]+[(x,(201,162,74,90)) for x in W.values()]+[(x,(60,60,70,255)) for x in ax.values()]
        g+=[(unary_union([Point(*f['beside'](ft,s)).buffer(.575*f['WIDE']) for s in (-1,1)]).convex_hull,(90,120,200,160)) for ft in f['FEET']+[f['FOOT']]]+[(Point(*f['LEVER_FEET'][0]).buffer(4),(200,60,60,255))]
        picture(g,'/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/v.png',900); print({k:tuple(round(z,1) for z in f[k.upper()]) for k in ax},round(f['RADIUS'],1))
    return bad,ov
if __name__=='__main__':
    print(test({},True)); n=0
    for v in samples(S,int(sys.argv[1]),4):
        b=test(v)
        if b[0] or b[1]: n+=1; print(b)
    print('bad',n)
