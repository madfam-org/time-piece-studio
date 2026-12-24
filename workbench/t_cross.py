from law import *
from shapely.geometry import box, LineString
S='keyless-works'
def slim(f,count,w,tip,add=.85,ded=1.3):
    m=f['module']; R=m*count/2; pts=[]
    pr=[(-w/2,-ded),(-w/2,0),(-tip/2,add),(tip/2,add),(w/2,0),(w/2,-ded)]
    for k in range(count):
        a=math.radians(360*k/count)
        for y,x in pr: pts.append(((R+x*m)*math.cos(a)-y*m*math.sin(a),(R+x*m)*math.sin(a)+y*m*math.cos(a)))
    return Polygon(pts).buffer(0)
def slices(wheel,x,z0,z1):
    b=wheel.bounds; g=wheel.intersection(LineString([(x,b[1]-1),(x,b[3]+1)])); gs=getattr(g,'geoms',[g])
    return unary_union([box(q.bounds[1],z0,q.bounds[3],z1) for q in gs if not q.is_empty])
def wind(v={},w=1.0,tip=.4,dip=.1):
    f=family(S,v); m=f['module']; n,N=f['winding_teeth'],f['crown_wheel_teeth']; R=m*N/2; xc=1.2*m-R; z0=f['WIND_R']-dip*f['plate']; z1=z0+f['plate']
    # drawn round z with outline (x,y): turned about x by 180 then about y by 90 -> y'=-y, z'=-x  (then z' = -x)
    pin=poly(f['clock_pinion_outline'](n,m,N)); pin=affinity.affine_transform(affinity.scale(pin,1,-1,origin=(0,0)),[0,1,-1,0,0,0])
    wh=slim(f,N,w,tip) if w else poly(f['clock_wheel_outline'](N,m,n)); wh=affinity.rotate(wh,180/N if n%2==0 else 0,origin=(0,0)); worst=(0,0)
    for i in range(24):
        a=i/24*2*360/n; p=affinity.rotate(pin,a,origin=(0,0)); q=affinity.rotate(wh,-a*n/N,origin=(0,0))
        for x in [k/14*f['WIND_LONG'] for k in range(15)]:
            s=slices(q,x-xc,z0,z1)
            if not s.is_empty:
                o=s.intersection(p).area
                if o>worst[0]: worst=(o,round(a,1),round(x,1))
    return worst
def sett(v={},w=1.0,tip=.4,up=.9,dz=-.1):
    f=family(S,v); m=f['module']; n,N=f['sliding_teeth'],f['setting_wheel_teeth']; R=m*N/2; L=f['LEFT']-f['slide']; E=f['END']; r=f['SLIDE_R']
    wh0=slim(f,N,w,tip); tipr=max(math.hypot(*p) for p in wh0.exterior.coords); xc=f['LEFT']-E-f['slide']-.1*m-(R-1.3*m); z0=-r-.1*m-f['plate']/2; z1=z0+f['plate']
    wh=affinity.rotate(wh0,180/N,origin=(0,0)); worst=(0,0)
    prof=lambda h: (up if h<.45*E else up+(0.44-up)*(h-.45*E)/(.55*E))*m
    prof=lambda h: up*m if h<.45*E else up*m+(.44*up*m-up*m)*(h-.45*E)/(.55*E)
    for i in range(24):
        a=i/24*2*360/n; q=affinity.rotate(wh,a*n/N,origin=(0,0))
        for h in [k/10*E for k in range(11)]:
            x=L-h; s=slices(q,x-xc,z0,z1)
            if s.is_empty: continue
            wd=prof(h); ring=Point(0,0).buffer(r+.7*m,64).difference(Point(0,0).buffer(.62*r,64))
            teeth=unary_union([affinity.rotate(box(.0,-wd/2,2*r,wd/2),0+360*k/n+(90 if False else 0),origin=(0,0)) for k in range(n)]).intersection(ring)
            # face drawn on +z then x-axis turn: put a tooth pointing to -z at a=0 when n odd..
            teeth=affinity.rotate(teeth,-90,origin=(0,0)) ; teeth=affinity.rotate(teeth,a,origin=(0,0))
            o=s.intersection(teeth).area
            if o>worst[0]: worst=(round(o,3),round(a,1),round(x,1))
    return worst
if __name__=='__main__':
    for w,t in ((1.57,.5),(1.2,.4),(1.0,.4),(.9,.3)): print(w,t,wind({},w,t), wind({},w,t,-.1),'|',sett({},w,t),sett({},w,t,1.0))
