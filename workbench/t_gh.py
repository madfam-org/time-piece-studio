from law import *
from collections import Counter
import sys
S_='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def model(v={}):
    f=family('grasshopper-escapement',v); R=f['R']; D=f['DEEP']
    t=poly(f['tooth']()); W=unary_union([rot(t,-f['PITCH']*k) for k in range(f['teeth'])]+[Point(0,0).buffer(R-1.3*D,96)])
    nb={s:poly(f['notch_block'](s)) for s in (-1,1)}
    def leg(s,ang,th): h=f['hinge_at'](th); return affinity.translate(rot(nb[s],ang),*h)
    return f,W,leg
def test(v={},draw=False,over=1.0):
    f,W,leg=model(v); A=f['HALF']; ims=[]; bad=[]; mx=0
    n=16
    # going clockwise: the left leg works from -A-over .. A ; then the right one takes over
    for side in (-1,1):
        for i in range(n+1):
            th=side*(-A-over+ (2*A+over)*i/n) if False else (-side)*0
            q=-A-over+(2*A+over)*i/n; th=q if side<0 else -q
            w=f['tooth_at'](side,th); wheel=rot(W,-w)
            act=leg(side,f['heading'](side,th),th); idle=leg(-side,f['resting'](-side,th),th)
            a=wheel.intersection(act).area; b=wheel.intersection(idle).area
            if a>.02*f['DEEP']**2: bad.append('push %d %.1f %.2f'%(side,th,a))
            if b>1e-3 and i<n: bad.append('wait %d %.1f %.2f'%(-side,th,b))
            if draw and i in(0,8,16): ims.append((wheel,act,idle,f['hinge_at'](th)))
        # overshoot: the other leg has taken over, the wheel is driven back, this leg leaps from its tooth to its rest
        th=(A+over)*(-side); w=f['tooth_at'](-side,th); wheel=rot(W,-w); a0=f['heading'](side,A*(-side)); a1=f['resting'](side,th)
        back=f['tooth_at'](-side,-side*A)-w
        for j in range(1,13):
            x=wheel.intersection(leg(side,a0+(a1-a0)*j/12,th)).area
            if x>2e-3*f['DEEP']**2: bad.append('leap %d %d %.3f'%(side,j,x))
        if draw: print('recoil',round(back,3),'leap',round(a1-a0,1))
    if draw:
        from PIL import Image; o=Image.new('RGB',(620*3,1240),'white')
        for k,(w,a,i,h) in enumerate(ims):
            picture([(w,(201,162,74,255)),(a,(170,60,50,255)),(i,(90,110,160,255)),(Point(*h).buffer(1.5),(0,0,0,255)),(Point(*f['ARBOR']).buffer(2),(0,0,0,255)),(LineString([h,a.centroid]).buffer(.3),(170,60,50,255)),(LineString([h,i.centroid]).buffer(.3),(90,110,160,255))],S_+'c.png',620); o.paste(Image.open(S_+'c.png'),(620*(k%3),620*(k//3)))
        o.save(S_+'v.png')
    return bad
from shapely.geometry import LineString
if __name__=='__main__':
    print(test({},True)[:8]); c=Counter()
    for v in samples('grasshopper-escapement',int(sys.argv[1]),3):
        x=test(v,over=.08*v['swing']); c.update(['bad' if x else 'ok'])
        if x and c['bad']<6: print(x[:3],len(x),*[f"{k}={v[k]}" for k in ("outer_dia","teeth","span","swing","arm_width")])
    print(c)
