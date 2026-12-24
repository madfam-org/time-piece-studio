from flat25 import *
import sys
S='big-date'; N=('program_wheel','units_disc','tens_disc','units_jumper','tens_jumper','program_jumper','day_finger','date_window')
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
def test(v={},draw=False):
    f=parts(S,v); at={k:f[k]() for k in N}
    if draw: show({k:at[k] for k in N if k!='date_window'},SCR+'v.png')
    bad=clashes(at); P=(f['PX'],f['PY']); T=f['thickness']; s=f['STEP']; u=t=0.0; ap=f['APART']
    for nm,disc_,o,n,z in (('units','units_disc',(ap,0),10,T*.4),('tens','tens_disc',(-ap,0),8,2.5*T)):
        g=level(at[disc_],z); w=level(at['program_wheel'],z); p=360/n; a=0.0
        near=Point(*o).buffer(f['UNITS']*1.2); star=lambda q,g=g,o=o: rot(g,q,o)
        for d in range(1,32):
            r=jumps(star,a,lambda b: rot(w,b,P).intersection(near),[-(d-1+i/36)*s for i in range(37)],p,1,60)
            if r[-1] is None: bad.append((nm,'jam',d)); break
            a=r[-1]; k=round(a/p)
            if abs(a-k*p)>.6: bad.append((nm,'not at rest',d,round(a-k*p,2))); break
            want=(d+1 if d<31 else 1); show_=(k+1)%10 if nm=='units' else k%4; w_=want%10 if nm=='units' else want//10
            if show_!=w_: bad.append((nm,'evening of',d,'shows',show_)); break
    g=level(at['program_wheel'],1.5*T); d0=affinity.translate(level(at['day_finger'],1.5*T),-P[0],-(P[1]-f['finger_axis'](31,f['R'],f['day_reach'],.66)))
    F=(P[0],P[1]-f['finger_axis'](31,f['R'],f['day_reach'],.66)); near=Point(*F).buffer(f['day_reach']*1.3)
    r=jumps(lambda q: rot(g,q,P).intersection(near),0,lambda b: affinity.translate(rot(d0,b),*F),sweep_(180,60,f['day_reach'],.3*f['R']*f['PITCH']),s,-1)
    if r[-1] is None or abs(r[-1]/s+1)>.02: bad.append(('day',r[-1] if r[-1] is None else round(r[-1]/s,2)))
    c=Point(*F).buffer(f['day_reach'])
    for o in ('program_jumper','units_jumper'):
        if level(at[o],1.5*T).intersection(c).area>.01: bad.append(('day finger sweeps',o))
    return bad
if __name__=='__main__':
    print(test({},True)); print(test(dict(disc_dia=150,figure_size=32,program_dia=190,day_reach=44,thickness=4,bore=10,blade=2,screw_dia=5,relief=1.4,gap=.8))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: n+=1; print(b[:5],{k:v[k] for k in ('disc_dia','program_dia','bore','day_reach','blade','screw_dia','thickness','gap')})
    print('bad',n)
