from flat25 import *
import sys
from t_chro import at_level, rot, area, about, SCR
S='split-seconds'
def test(v={},draw=None):
    f=parts(S,v); g={n:f[n]() for n in ('split_wheel','heart_piece','roller_lever','left_clamp','right_clamp')}; bad=[]
    w={k:v[k] for k in ('wheel_dia','thickness','gap','post_dia','play') if k in v}; c=parts('chronograph-works',w); C0=c['SWITCH']; C=f['SWITCH']
    g['switch']=c['column_wheel']().translate((-C0[0],-C0[1],0)).at(C[0],C[1],-25-30)      # gaps at both sides
    for k,q in g.items():
        for z in {(a+b)/2 for _,a,b in q.l}:
            if at_level(q,z).geom_type!='Polygon': bad.append(('pieces',k)); break
    bad+=clashes(g)
    if draw: show(g,SCR+draw+'0.png',1200)
    T,LV,X=f['T'],f['LEVEL'],f['CROSS']
    # the switch opens and closes both together
    for t in range(0,61):
        a=[]
        for k,z,sg in (('left_clamp',T/2,1),('right_clamp',LV+T/2,-1)):
            s=rot(at_level(g['switch'],z),-t,C); q=at_level(g[k],z); d=0.0
            while area(s,rot(q,sg*d,X))>1e-3 and d<f['OPEN']+3: d+=.1
            a.append(d)
        if max(a)>f['OPEN']+.6: bad.append(('jam',t,a)); break
        if t in (0,30,60) and (abs(a[0]-(f['OPEN'] if t==30 else 0))>.4 or abs(a[0]-a[1])>.15): bad.append(('orders',t,a))
    if not bad or draw:
        o=dict(g,switch=g['switch'].translate((-C[0],-C[1],0)).at(C[0],C[1],-30)); sp=lambda s,a: s.translate((-X[0],-X[1],0)).at(X[0],X[1],a)
        o['left_clamp']=sp(g['left_clamp'],f['OPEN']); o['right_clamp']=sp(g['right_clamp'],-f['OPEN']); bad+=[('open',)+c for c in clashes(o)]
        gap=at_level(o['left_clamp'],T/2).distance(at_level(g['split_wheel'],T/2))
        if gap<.05*f['R']: bad.append(('opens little',gap))
        if draw: show(o,SCR+draw+'1.png',1200)
    # the roller: always falls toward the hollow
    z=f['TOP']+T/2; he=at_level(g['heart_piece'],z); le=at_level(g['roller_lever'],z); P=f['PIVOT']; ro=Point(0,f['RIDE']+.04).buffer(f['roller']/2,48); up={}
    d=0.0
    for a in list(range(0,181,3))+list(range(180,-181,-3)):
        h=rot(he,a)
        while area(h,rot(le,-d,P))>1e-3 and d<45: d+=.1
        while area(h,rot(le,-(d-.1),P))<=1e-3 and d>0: d-=.1
        if d>44: bad.append(('roller jam',a)); break
        if area(h.buffer(.15),rot(ro,-d,P))<1e-4: bad.append(('arm rubs',a,round(d,1))); break
        up[a]=d
    for a in range(9,170,3):
        for s in (1,-1):
            if up.get(s*a,0)<=up.get(s*(a-3),0)+.01: bad.append(('flat',s*a,round(up.get(s*a,0),2))); 
    return bad[:6]
if __name__=='__main__':
    print(test({},'s')); print(test(dict(wheel_dia=160,ridges=150,roller=9,spring=1.8,thickness=5,gap=1,post_dia=5,play=.3))); n=0
    if len(sys.argv)>1:
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b,v)
        print('bad',n)
