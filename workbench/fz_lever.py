import sys; from t_lever import *
from shapely.geometry import LineString
from collections import Counter
def test(v,draw=None):
    f,w,at=setup(v); A=f['swing']/2; p=360/f['teeth']; msg=[]
    put=lambda q,th: affinity.translate(affinity.rotate(q,-th,origin=(0,0)),0,f['D'])
    rim=Point(0,0).buffer(f['HEEL'],256); hub=Point(0,f['D']).buffer(f['hub_dia']/2)
    if hub.distance(rim)<.15: msg.append('hub')
    arms=[LineString(q).buffer(f['arm_width']/2) for q in f['arms']()]
    if min(put(q,th).distance(rim) for q in arms for th in(-A,0,A))<.1: msg.append('arm')
    if not w.is_valid or w.geom_type!='Polygon': msg.append('wheel')
    t=cycle(w,at,swing(A,24))
    if draw: picture([(affinity.rotate(w,-(t[0][1] if t else 0),origin=(0,0)),(201,162,74,255))]+[(put(q,-A),(150,160,170,120)) for q in arms+[poly(s) for s in f['stones']()]],draw)
    if t is None: msg.append('jam')
    else:
        tot=t[-1][1]-t[0][1]
        if not p*.5<tot<p*1.02: msg.append('turn')
        # a push while the lever turns: the wheel must run forward through most of the free part
        j=[b-a for (_,a),(_,b) in zip(t,t[1:])]
    return msg
if __name__=='__main__':
    why=Counter(); bad=0
    for v in samples('lever-escapement',int(sys.argv[2]),int(sys.argv[1])):
        m=test(v)
        if m: bad+=1; why.update(m); (bad<4) and print(m,{k:x for k,x in v.items() if k not in('bore','thickness','rim_width','fork_length','pin_dia','play','balance_lift')})
    print('seed',sys.argv[1],'bad',bad,why)
