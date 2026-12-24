from flat25 import *
import sys
S='clock-arbors'
def test(v={},draw=None):
    f=parts(S,v); bad=[]
    W=f['ratchet_wheel']().shadow() if False else poly(f['WHEEL']); W=affinity.rotate(W,f['STEP']/2,origin=(0,0))
    C=f['click']().shadow(); P=f['PIVOT']; sp=f['click_spring']().shadow()
    n=len(getattr(C,'geoms',[C]));
    if n!=1: bad.append(('click pieces',n))
    if len(getattr(sp,'geoms',[sp]))!=1: bad.append('spring pieces')
    if C.intersection(W).area>1e-3: bad.append(('rest overlap',C.intersection(W).area))
    if C.intersection(sp).area>1e-3: bad.append(('spring overlap',C.intersection(sp).area))
    if C.distance(sp)>.3: bad.append(('spring off',C.distance(sp)))
    at=lambda a: affinity.rotate(C,-a,origin=P)      # a>0 lifts the nose outward
    clash=lambda w,a: affinity.rotate(W,w,origin=(0,0)).intersection(at(a)).area>1e-4*f['module']**2
    # unwinding: clockwise is stopped soon, and lifting is not what the push asks for
    back=next((k*.1 for k in range(0,200) if clash(-k*.1*f['STEP']/10,0)),None)
    if back is None or back>6: bad.append(('does not stop',back))
    # winding: counterclockwise over one tooth, the click follows with the least lift
    top=0
    for k in range(41):
        w=f['STEP']*k/40; a=0
        while clash(w,a) and a<30: a+=.1
        if a>=30: bad.append(('jams',k)); break
        top=max(top,a)
    lift=math.radians(top)*f['LONG']
    if lift>f['FOOT'][0]-f['BACK']-.85*f['ARM']-f['BLADE']-.55*f['ARM']: bad.append(('no room to lift',lift,f['ARM']))
    if affinity.rotate(C,-top,origin=P).intersection(Point(f['FOOT']).buffer(.85*f['ARM'])).area>1e-3: bad.append('foot in the way')
    return (bad if v or bad else dict(back=back,top=round(top,2),lift=round(lift,2),room=f['FOOT'][0]-f['BACK']-.85*f['ARM'],tip=f['TIP']))
print(test(),test(dict(between=50,arbor_dia=5,pivot_dia=3,pivot_long=4,collar_at=20,module=2,square=6,thickness=4,through=40))); n=0
for v in samples(S,60,int(sys.argv[1]) if len(sys.argv)>1 else 1):
    b=test(v)
    if b: n+=1; print(b,{k:v[k] for k in ('module','ratchet_teeth','play','square') if k in v})
print('bad',n)
f=parts(S,{}); m=f['module']; A=affinity.rotate(poly(f['blunt_outline'](36)),5,origin=(0,0)); worst=0
for crown in (20,32,60):
    B=poly(f['blunt_outline'](crown)); d=m*(36+crown)/2
    for k in range(20):
        w=360/36*k/20; worst=max(worst,affinity.rotate(A,w,origin=(0,0)).intersection(affinity.translate(affinity.rotate(B,180-w*36/crown,origin=(0,0)),d,0)).area)
print('crown wheel meets ratchet by',round(worst,4))
