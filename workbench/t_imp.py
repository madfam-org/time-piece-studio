from flat25 import *
import sys
S='impulse-clock'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
hit=lambda a,b: a.intersection(b).area>1e-3
def cycle_(f,n=24):
    """One impulse: back and forth. -> [(lever, driving pawl, holding pawl, wheel)]"""
    w=f['minute_wheel']().shadow(); d=f['driving_pawl']().shadow(); h=f['holding_pawl']().shadow(); P=f['PIN']; Q=f['AXIS']; c=h.interiors[0].centroid; H=(c.x,c.y); a=0.0; ang=0.0; hold=0.0; out=[]
    def place(l,t):   # the pawl hangs on the lever's pin and has its own angle
        x,y=P[0]-Q[0],P[1]-Q[1]; r=math.radians(l); dx=x*math.cos(r)-y*math.sin(r)-x; dy=x*math.sin(r)+y*math.cos(r)-y
        return affinity.translate(rot(d,t,P),dx,dy)
    ls=[f['SWING']*(1-math.cos(math.pi*i/n))/2 for i in range(n+1)]
    for i,l in enumerate((ls+ls[-2::-1])*2):
        fwd=i%(2*n+1)>n
        if fwd:
            k=0; keep=ang; most=math.degrees(.35*f['DEPTH']/f['LONG'])
            free=lambda: next((keep+most*i/6 for i in range(7) if not hit(rot(w,-a),place(l,keep+most*i/6))),None)      # it may ride up a slope a little
            while free() is None and k<80: a+=f['STEP']/40; k+=1
            ang=free() if k<80 else ang
            if k==80: return None
        k=0
        while hit(rot(w,-a),place(l,ang)): 
            ang+=.1; k+=1
            if k>400: return None
        while not hit(rot(w,-a),place(l,ang-.1)) and ang>-12: ang-=.1
        k=0
        while hit(rot(w,-a),rot(h,hold,H)):
            hold+=.1; k+=1
            if k>400: return None
        while not hit(rot(w,-a),rot(h,hold-.1,H)) and hold>-12: hold-=.1
        out.append((l,ang,hold,a))
    return out
def test(v={},draw=False):
    f=parts(S,v); M=('minute_wheel','armature_lever','driving_pawl','holding_pawl','contact_cam','contact_blades'); at={n:f[n]() for n in M}; bad=clashes(at)
    if draw: show(at,SCR+'v.png')
    for n in M:
        if n!='armature_lever' and at[n].shadow().geom_type!='Polygon': bad.append(n)
    r=cycle_(f)
    if r is None: return bad+['jams']
    r=r[len(r)//2-1:]; go=(r[-1][3]-r[0][3])/f['STEP']
    if abs(go-1)>.05: bad.append(('steps',round(go,2)))
    if abs(r[-1][1]-r[0][1])>.4 or abs(r[-1][2]-r[0][2])>.4: bad.append(('not back',r[0],r[-1]))
    return bad
if __name__=='__main__':
    print(test({},True),test(dict(teeth=120,wheel_dia=100,noses=2,pawl_arm=40))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: n+=1; print(b[:4],v)
    print('bad',n)
