import sys; sys.path.insert(0,'.')
exec(open('parts/commons-lib/hardware/clock_teeth.py').read())
from law import *
import random
def mesh(Nw,Np,m,lantern=False,play=.2):
    if lantern:
        d=1.05*m; w=poly(lantern_wheel_outline(Nw,m,Np,d,play)); p=unary_union([Point(*polar(m*Np/2,360*k/Np+180)).buffer(d/2,32) for k in range(Np)])
        off=0.0; w=affinity.rotate(w,180/Nw*0,origin=(0,0))
    else:
        w=poly(clock_wheel_outline(Nw,m,Np)); p=poly(clock_pinion_outline(Np,m,Nw)); p=affinity.rotate(p,180+180/Np,origin=(0,0))
    D=m*(Nw+Np)/2; W=[]; lo_=[]
    for i in range(24):
        a=360/Nw*i/24; ww=affinity.rotate(w,-a,origin=(0,0)); ideal=a*Nw/Np
        # pinion free range either side
        hit=lambda q: affinity.translate(affinity.rotate(p,q,origin=(0,0)),D,0).intersection(ww).area>1e-3*m*m
        f=[]
        for s in (1,-1):
            x=0
            while not hit(ideal+s*x) and x<40: x+=.1
            f.append(x)
        W.append(f)
    return [round(v,1) for v in (max(a for a,_ in W),min(a for a,_ in W),max(b for _,b in W),min(b for _,b in W))]
for Nw,Np in ((60,8),(80,10),(30,10),(32,8),(96,12),(24,12),(64,6),(45,15),(120,7)):
    print(Nw,Np,'cut',mesh(Nw,Np,1.5),'lantern',mesh(Nw,Np,1.5,True), 'add', round(wheel_addendum(Nw,1,Np),3))
