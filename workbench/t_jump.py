from flat25 import *
import random
ns={}
src=open('parts/commons-lib/hardware/clock_jumps.py').read().replace('import cadquery as cq',''); exec(src,ns); ns.update(HELPERS)
def trial(n,tip,root,reach,bite,wide):
    inward=tip<root; pit=360/n; ax=ns['finger_axis'](n,tip,reach,bite,inward); w=wide*2*math.pi*tip/n
    sp=poly(ns['star_points'](n,tip,root)); big=Point(0,0).buffer(root+8,64)
    star=(lambda a: big.difference(affinity.rotate(sp,a,origin=(0,0)))) if inward else (lambda a: affinity.rotate(sp,a,origin=(0,0)))
    f0=LineString([(0,0),(reach-w/2,0)]).buffer(w/2)
    drv=lambda b: affinity.translate(affinity.rotate(f0,b,origin=(0,0)),ax,0)
    rest=pit/2; h=math.degrees(math.asin(min(1,tip*math.sin(bite*2*math.pi/n)/reach)))+25; t=jumps(star,rest,drv,sweep_(0 if inward else 180,min(h,120),reach,w),pit,1 if inward else -1)
    return None if t[-1] is None else round((t[-1]-rest)/pit,2)
if __name__=='__main__':
    import sys; r=random.Random(int(sys.argv[1])); from collections import Counter; C={}
    for q in range(26):
        n=r.choice([7,10,12,24,31,59]); tip=r.uniform(15,50); deep=r.uniform(.5,1.1)*math.pi*tip/n; inward=q%2; root=tip+deep if inward else tip-deep; reach=r.uniform(.3,.8)*tip
        for bite in (.55,.62,.7):
            for wide in (.15,.3):
                if tip*math.sin(bite*2*math.pi/n)>.8*reach: continue
                k=trial(n,tip,root,reach,bite,wide); C.setdefault((inward,bite,wide),Counter())[k]+=1
                if k!=(1 if inward else -1): print(n,inward,'deep/pitch',round(deep/(2*math.pi*tip/n),2),'reach/tip',round(reach/tip,2),bite,wide,k)
    for k in sorted(C): print(k,dict(C[k]))
