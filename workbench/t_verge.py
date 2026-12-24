from law import *
import sys
from collections import Counter
S='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def model(v={}):
    f=family('verge-escapement',v); P=f['PITCH']; h=f['tooth_height']
    gap=f['gap_points'](); g=poly([(x,z-f['band']-h) for x,z in gap])
    body=poly([(-5*P,-h-3),(6*P,-h-3),(6*P,0),(-5*P,0)])
    rack=body.difference(unary_union([affinity.translate(g,k*P,0) for k in range(-5,6)]))
    return f,P,h,rack
def run(v={},draw=None,amp=28,steps=40):
    f,P,h,rack=model(v); H=f['ABOVE']; dl=f['flag_angle']; fl=poly(f['flag_points'](1))
    # hanging: direction angle a from straight down toward +x, body on the +x side of the face
    put=lambda a: affinity.translate(affinity.rotate(fl,-90+a,origin=(0,0)),0,H)
    hit=lambda s,psi: affinity.translate(rack,s,0).intersection(put(psi)).area+affinity.translate(rack,s+P/2,0).intersection(put(dl-psi)).area>1e-3
    a=None; T={}
    for i in range(-steps,steps):
        psi=dl/2+amp*math.sin(2*math.pi*(i%steps)/steps)
        if a is None:
            c=[x*P/60 for x in range(60) if not hit(x*P/60,psi)]
            if not c: return f'closed at {psi:.0f}',None
            a=c[0]
        n=0
        if hit(a,psi):
            while hit(a,psi):
                a-=.05; n+=1
                if n*.05>P*.6: return f'jam at {psi:.0f}',None
        else:
            while not hit(a+.05,psi):
                a+=.05; n+=1
                if n*.05>P: return f'free at {psi:.0f}',None
        T[i%steps]=a
    if draw:
        i=int(draw[1]*steps); psi=dl/2+amp*math.sin(2*math.pi*i/steps); s=T[i]; win=poly([(-1.5*P,-h-3),(1.5*P,-h-3),(1.5*P,H+f['staff_dia']),(-1.5*P,H+f['staff_dia'])])
        k=lambda x: ((x+1.5*P)%P)
        A=affinity.translate(rack,s%P,0).intersection(win); B=affinity.scale(affinity.translate(rack,(s+P/2)%P,0).intersection(win),-1,1,origin=(0,0))
        picture([(A,(201,162,74,255)),(put(psi),(120,140,170,255)),(affinity.translate(B,3.4*P,0),(201,162,74,255)),(affinity.translate(affinity.scale(put(dl-psi),-1,1,origin=(0,0)),3.4*P,0),(120,140,170,255))],draw[0])
    vals=[T[i] for i in range(steps)]; fwd=max(vals)-min(vals)
    j=[round(b-a,2) for a,b in zip(vals,vals[1:]) if b-a>1.0]; return 'ok',(round(fwd,2),round(P,2),j)
if __name__=='__main__':
    print(run({},(S+'v1.png',0))); print(run({},(S+'v2.png',.25)))
    c=Counter()
    for v in samples('verge-escapement',int(sys.argv[1]),5):
        r=run(v); c[r[0].split()[0]]+=1
        if r[0]!='ok' and c[r[0].split()[0]]<4: print(r[0],{k:x for k,x in v.items() if k in('teeth','wheel_dia','wall','tooth_height','staff_dia','flag_angle','drop','thickness')})
    print(c)
