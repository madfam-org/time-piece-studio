from flat25 import *
import sys
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a: affinity.rotate(g,a,origin=(0,0))
def level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
def jh(v={},draw=None):
    f=parts('jumping-hours',v); at={k:f[k]() for k in ('hour_disc','hour_finger','hour_jumper','hour_plate')}
    if draw: show(at,SCR+draw)
    bad=clashes(at); T=f['thickness']/2; g=level(at['hour_disc'],T); d0=affinity.translate(level(at['hour_finger'],T),0,f['AXIS']); n=f['disc_hours']
    dr=lambda b: affinity.translate(rot(d0,b),0,-f['AXIS'])
    t=jumps(lambda a:rot(g,a),0,dr,sweep_(180,110,f['finger_reach'],f['WIDE']),360/n,-1)
    if t[-1] is None or abs(t[-1]*n/360+1)>.01: bad.append(('jump',t[-1] if t[-1] is None else round(t[-1]*n/360,2)))
    if unary_union([dr(a) for a in range(0,360,5)]).intersection(at['hour_jumper'].shadow()).area>.01: bad.append('finger-jumper')
    return bad
def tz(v={},draw=None):
    f=parts('time-zone-rings',v); w=f['zone_wheel'](); s=f['zone_star']().at(a=0)
    if draw: show({'w':w,'s':s},SCR+draw)
    a=clashes({'w':w,'s':s}); b=clashes({'c':f['city_ring'](),'d':f['day_ring']()}); u=unary_union([p for p,_,_ in w.l])
    return a+b+([] if u.geom_type=='Polygon' else ['pieces'])
if __name__=='__main__':
    for nm,t,S,ex in (('jh',jh,'jumping-hours',dict(disc_hours=24,figure_size=9,disc_dia=130,star_dia=70,finger_reach=30)),('tz',tz,'time-zone-rings',{})):
        print(nm,t({},nm+'.png'),t(ex)); n=0
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            if 'disc_hours' in v: v['disc_hours']=24 if v['disc_hours']>18 else 12
            b=t(v)
            if b: n+=1; print(b,v)
        print('bad',n)
