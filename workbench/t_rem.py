from flat25 import *
from law import cycle
import sys
S='remontoire'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def test(v={},draw=False,n=60):
    f=parts(S,v); at={k:f[k]() for k in ('rounded_cam','stop_fork','stop_wheel','spring_wheel')}; cam,fk,wh=(at[k].shadow() for k in ('rounded_cam','stop_fork','stop_wheel')); P=(-f['fork_arm'],0); W=(-f['fork_arm']-f['AWAY'],0); bad=[]
    for k in at:
        if at[k].shadow().geom_type!='Polygon': bad.append(k)
    A=[]
    for i in range(2*n):                                  # where the fork stands: midway between the two angles where a jaw touches the cam
        c=rot(cam,120*i/(2*n)); xs=[(x-P[0],y) for x,y in c.exterior.coords]
        def off(a):                                        # how far the cam's middle stands off the line between the jaws
            u=[y*math.cos(math.radians(a))-x*math.sin(math.radians(a)) for x,y in xs]; return (max(u)+min(u))/2
        lo,hi=-20.,20.
        for _ in range(40):
            m=(lo+hi)/2; lo,hi=(m,hi) if off(m)>0 else (lo,m)
        if c.intersection(rot(fk,lo,P)).area>2e-3: return bad+[('cam jams',round(c.intersection(rot(fk,lo,P)).area,4))]
        A.append((lo,lo))
    t=cycle(affinity.translate(wh,-W[0],0),lambda q: affinity.translate(rot(fk,q,P),-W[0],0),[(a+b)/2 for a,b in A],step=.1)
    if draw:
        a=sum(A[0])/2; show({'c':at['rounded_cam'],'f':L25([(rot(p,a,P),x,y) for p,x,y in at['stop_fork'].l]),'w':L25([(rot(p,t[0][1] if t else 0,W),x,y) for p,x,y in at['stop_wheel'].l]),'s':at['spring_wheel']},SCR+'v.png')
    if t is None: return bad+['wheel jams']
    turn=abs(t[-1][1]-t[0][1])
    if abs(turn/f['STEP']-1)>.03: bad.append(('teeth per third of a turn',round(turn/f['STEP'],2)))
    big=[round(abs(y[1]-x[1])/f['STEP'],2) for x,y in zip(t,t[1:]) if abs(y[1]-x[1])>.2*f['STEP']]
    if len(big)!=2 : bad.append(('drops',big))
    return bad
if __name__=='__main__':
    print(test({},True),test(dict(cam_wide=40,fork_arm=66,stone_arm=66,stop_dia=84,stone_wide=4,spring_dia=80,bore=6,thickness=4))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v,n=36)
        if b: n+=1; print(b[:4],v)
    print('bad',n)
