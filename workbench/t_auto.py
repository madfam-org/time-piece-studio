from flat25 import *
import sys
S='automatic-winding'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def test(v={},draw=False):
    f=parts(S,v); at={n:f[n]() for n in ('winding_rotor','pawl_lever','pawl_wheel')}; ow={n:f[n]() for n in ('oneway_rim','oneway_hub')}
    if draw: show(at,SCR+'v.png'); show(ow,SCR+'w.png')
    bad=clashes(at)+clashes(ow)
    for n,s in {**at,**ow}.items():
        u=s.shadow() if n!='winding_rotor' else unary_union([p for p,a,b in s.l if b>f['thickness']+1])
        if u.geom_type!='Polygon': bad.append(n)
    le=at['pawl_lever'].shadow(); w=at['pawl_wheel'].shadow(); C=(f['centre'],0)
    # the lever goes forward: how far does its upper claw carry the wheel; then back: how far does the lower
    def push(dx,a,way=-1):
        d=affinity.translate(le,dx,0)
        for k in range(400):
            if affinity.rotate(w,a,origin=C).intersection(d).area<2e-3: return a
            a+=way*.1
        return None
    return bad
if __name__=='__main__':
    print(test({},True),test(dict(rotor_dia=80,eccentric_dia=9,throw=1.4,wheel_dia=32,teeth=45,centre=34,arm_wide=1.2,bore=3,thickness=1.6,rim_height=3))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: n+=1; print(b[:4],v)
    print('bad',n)
