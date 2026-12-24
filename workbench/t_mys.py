from flat25 import *
import sys
S='mystery-dial'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def test(v={},draw=False):
    f=parts(S,v); at={n:f['mystery_'+n]() for n in ('rim','glass','pinion','frame','cover')}
    if draw: show(at,SCR+'v.png')
    bad=clashes(at); N,L,D=f['teeth'],f['pinion_teeth'],f['AWAY']
    for i in range(1,6):
        a=360/N*i/6; b=a*N/L; r=at['rim'].at(a=a); p=at['pinion'].translate((0,D,0)).at(0,-D,-b); c=common(r,p)+common(p,at['frame'])+common(r,at['frame'])
        if c>.05: bad.append((i,round(c,2)))
    for n in at:
        if at[n].shadow().geom_type!='Polygon': bad.append(n)
    return bad
if __name__=='__main__':
    print(test({},True),test(dict(teeth=160,module=1.2,pinion_teeth=16,thickness=4,glass_thick=2,ring_wide=7,wall=3.5,bore=5,screw_dia=3)))
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: print(b[:4],v)
