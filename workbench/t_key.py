from law import *
import sys
from shapely.geometry import LineString
S='keyless-works'; rot=lambda g,a,o: affinity.rotate(g,a,origin=o)
cap=lambda a,b,w: LineString([a,b]).buffer(w/2)
def levers(v={}):
    f=family(S,v); w=f['lever_width']; L=f['LEVER_AT']; N=f['NOSE_AT']; c=(L[0],N[1]); pin=(f['SLOT_X'],0)
    lever=unary_union([cap(L,pin,w),cap(L,c,w),cap(c,N,2*f['NOSE']),cap(L,f['CLICK'],.8*w),Point(L).buffer(.6*w+.3)])
    Y=f['YOKE_AT']; yoke=unary_union([cap(Y,(f['YOKE_X'],0),w),Point(Y).buffer(.65*w+.3)])
    H=f['STOP_AT']; n=f['stop_nose'](); hack=unary_union([cap(H,n,2*f['NOSE']),cap(H,(H[0]-.8*f['yoke_arm'],H[1]+.25*f['yoke_arm']),.3*w),Point(H).buffer(.65*w)])
    return f,lever,yoke,hack
def hack_turn(f,yoke,hack,ang):
    y=rot(yoke,ang,f['YOKE_AT']); a=0.
    while rot(hack,a,f['STOP_AT']).intersection(y).area>1e-3 and a<40: a+=.1
    return a
def yoke_turn(f,lever,yoke,k):
    """The yoke is pushed by the lever: the least turn that clears it."""
    l=rot(lever,-f['SWING']*k,f['LEVER_AT']); a=0.
    while rot(yoke,a,f['YOKE_AT']).intersection(l).area>1e-3 and a<40: a+=.05
    return a
def test(v={}):
    f,l,y,h=levers(v); bad=[]
    if l.intersection(y).area>1e-3: bad.append('in %.2f'%l.intersection(y).area)
    a=yoke_turn(f,l,y,1.0)
    if abs(a-f['LEAN'])>.15: bad.append('slide %.2f for %.2f'%(a,f['LEAN']))
    b=hack_turn(f,y,h,a)
    if not 1<b<39: bad.append('hack %.1f'%b)
    if h.intersection(l).area>1e-3: bad.append('hack-lever')
    return bad,(round(l.distance(y),2),round(a,2),round(b,2),round(f['SWING'],1))
if __name__=='__main__':
    print(test()); n=0
    for v in samples(S,int(sys.argv[1]),4):
        b=test(v)
        if b[0]: n+=1; print(b,{k:v[k] for k in ('stem_dia','pull','slide','module','lever_arm','yoke_arm','lever_width','sliding_teeth')})
    print('bad',n)
