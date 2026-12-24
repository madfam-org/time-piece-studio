from flat25 import *
import sys
S='chronometer-gimbal'
def test(v={}):
    f=parts(S,v); bad=[]
    if f['GRIP']<.8*f['pin_dia']: bad.append(('grip',f['GRIP']))
    corner=(f['HALF']-f['CORNER'])*2**.5+f['CORNER']; far=f['POST']*2**.5
    if far+f['ARM']>corner-.3: bad.append(('arm in the corner',far+f['ARM'],corner))
    if far-f['POST_R']<f['SWEEP']+.3: bad.append(('post in the way',far-f['POST_R'],f['SWEEP']))
    L=far-(f['RING_IN']+.15*f['ring_width']); 
    # parked along the wall: does any turn of the arm clear the sphere?
    from shapely.geometry import LineString,Point
    import math
    ok=False
    for a in range(180,361,3):
        s=LineString([(f['POST'],f['POST']),(f['POST']+(L-f['ARM'])*math.cos(math.radians(a)),f['POST']+(L-f['ARM'])*math.sin(math.radians(a)))]).buffer(f['ARM'])
        if s.distance(Point(0,0))>f['SWEEP']+.2 and max(s.bounds)<f['HALF']-.2: ok=True; best=a; break
    if not ok: bad.append('no place to park')
    if f['BOSS']/2>f['SEAM']+0 and False: pass
    return bad if bad else (best if v=={} else [])
print(test()); print(test(dict(bore=60,depth=26,ballast=5,hang=20,ring_width=4,ring_height=8,pin_dia=3)))
n=0
for v in samples(S,60,1):
    b=test(v)
    if b: n+=1; print(b,v)
print('bad',n)
