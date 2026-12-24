from flat25 import *
import sys
from t_chro import at_level, rot, area, SCR
S='tourbillon'; N=('cage_base','cage_bridge','escape_pinion','fixed_wheel','tourbillon_bridge')
def test(v={},draw=None):
    f=parts(S,v); g={n:f[n]() for n in N}; bad=clashes(g,[('cage_base','cage_bridge')]); T,G,E=f['T'],f['G'],f['E']
    if draw: show(g,SCR+draw+'.png',1200)
    # the pinion rolls round the fixed wheel: seen from the cage the wheel turns by -a and the pinion by a*Z/z
    z=-G-T/2; w=at_level(g['fixed_wheel'],z); p=at_level(g['escape_pinion'],z); Z,l=f['fixed_teeth'],f['leaves']; worst=0; gap=9
    for k in range(40):
        a=360/Z*k/13+ (90 if k>30 else 0); q=rot(p,a*Z/l,(0,-E)); u=rot(w,-a); worst=max(worst,area(q,u)); gap=min(gap,q.distance(u))
    if worst>.02: bad.append(('mesh',round(worst,3)))
    if not gap<.25*f['M']: bad.append(('no contact',round(gap,2)))
    c=at_level(g['cage_bridge'],f['UP']+T/2); 
    if c.geom_type!='Polygon': bad.append('bridge in pieces')
    # third wheel: room beside the feet
    return bad[:6]
if __name__=='__main__':
    print(test({},'k'),test(dict(escape_at=113.9, lever_at=67.7, cage_height=50, thickness=4, post_dia=3)))
    if len(sys.argv)>1:
        n=0
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b,v)
        print('bad',n)
