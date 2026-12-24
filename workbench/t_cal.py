from flat25 import *
import sys
S='calendar-works'
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
def test(v={},draw=False):
    f=parts(S,v); at={k:f[k]() for k in ('date_ring','day_disc','date_wheel','date_jumper','day_jumper','corrector')}
    if draw: show({k:at[k] for k in at},SCR+'v.png')
    bad=clashes(at); T=f['thickness']/2; L=f['LOW']+T; M=f['MIDNIGHT']
    rot=lambda g,a: affinity.rotate(g,a,origin=(0,0))
    for nm,shape,z,n,reach,way in (('date',at['date_ring'],T,31,f['finger_reach'],1),('day',at['day_disc'],L,7,f['DAY_REACH'],-1)):
        g=level(shape,z); d0=affinity.translate(level(at['date_wheel'],z),0,M); pit=360/n
        dr=lambda b: affinity.translate(rot(d0,b),0,-M); star=lambda a: rot(g,a)
        w=f['WIDE']; t=jumps(star,0,dr,sweep_(-90,100,reach,w*1.5),pit,way)
        if t[-1] is None or abs(t[-1]/pit-way)>.01: bad.append((nm,t[-1] if t[-1] is None else round(t[-1]/pit,2)))
        b=unary_union([dr(a) for a in range(-180,180,5)])
        for o in ('date_jumper','day_jumper','corrector'):
            if level(at[o],z).intersection(b).area>1e-2: bad.append((nm+' finger sweeps',o))
    return bad
if __name__=='__main__':
    print(test({},True)); print(test(dict(ring_dia=220,band=24,figure_size=15,day_disc_dia=104,name_size=11,finger_reach=24,bore=8))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 4):
        b=test(v)
        if b: n+=1; print(b,{k:v[k] for k in ('ring_dia','band','day_disc_dia','bore','finger_reach','blade','screw_dia')})
    print('bad',n)
