from law import *
from collections import Counter
import sys
S='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def test(v,draw=None):
    f=family('cylinder-escapement',v); w=unary_union([poly(turnp(f,k)) for k in range(f['teeth'])]); p=360/f['teeth']; b=poly(f['shell_points'](f['shell']))
    at=lambda q: affinity.translate(affinity.rotate(b,q,origin=(0,0)),0,f['CENTRE'])
    A=f['lift']/2+18; t=cycle(w,at,swing(A,50),step=.03); m=[]
    if draw and t:
        i=len(t)//4*0; picture([(affinity.rotate(w,-t[i][1],origin=(0,0)).intersection(Point(0,f['CENTRE']).buffer(f['PITCH']*1.6)),(201,162,74,255)),(at(t[i][0]),(150,160,170,255))],draw)
        print([(round(a,1),round(b,2)) for a,b in t[::6]], jumps(t,.35))
    if t is None: return ['jam']
    if not p*.5<t[-1][1]-t[0][1]<p*1.02: m.append('turn')
    return m
def turnp(f,k): return f['turn'](f['tooth_points'](),360/f['teeth']*k)
if __name__=='__main__':
    print(test({},S+'cy.png')); why=Counter(); n=0
    for v in samples('cylinder-escapement',int(sys.argv[1]),3):
        m=test(v)
        if m: n+=1; why.update(m); (n<4) and print(m,{k:x for k,x in v.items() if k in('teeth','outer_dia','tooth_depth','lift','shell','play','wall')})
    print(n,why)
