from law import *
from collections import Counter
import sys
S_='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
class M:
    def __init__(s,v={}):
        f=s.f=family('gravity-escapement',v); s.F=unary_union([poly(f['leg_points'](f['HOLD']+120*k)) for k in range(3)]); s.B=unary_union([poly(f['leg_points'](-f['HOLD']-60+120*k)) for k in range(3)])
        s.pins=unary_union([Point(*f['clock_point'](f['CRANK'],30-f['SHIFT']+120*k)).buffer(f['PIN'],24) for k in range(3)])
        s.P={1:(f['apart']/2,f['H']),-1:(-f['apart']/2,f['H'])}; s.blk={k:poly(f['block_points'](k)) for k in (1,-1)}; s.fin={k:poly(f['finger_points'](k)) for k in (1,-1)}
        s.low=-math.degrees(f['CRANK']/ (f['H']-f['CRANK']))*0.98
    def arm(s,side,least,w):
        """How far out an arm stands (degrees, 0 = raised): on its stop, on the pendulum or on a pin."""
        p=rot(s.pins,-w); hit=lambda a: rot(s.fin[side],side*a,s.P[side]).intersection(p).area>1e-4
        a=least
        if not hit(a): return a
        hi=a
        while hit(hi):
            hi+=.25
            if hi>8: return None
        lo=hi-.25
        for _ in range(8):
            m=(lo+hi)/2; lo,hi=(m,hi) if hit(m) else (lo,m)
        return hi
    def run(s,A=2.2,n=36):
        """[(pendulum, wheel, right arm, left arm)] over one period; the pendulum meets a raised arm at 0.35 degrees."""
        w=0.0; out=[]
        for i in range(-2*n,2*n):
            q=A*math.sin(math.pi*i/n); least={1:max(s.low,q-.35),-1:max(s.low,-q-.35)}; step=1.0
            def state(x):
                a={k:s.arm(k,least[k],x) for k in (1,-1)}
                if None in a.values(): return None
                ok=rot(s.F,-x).intersection(rot(s.blk[1],a[1],s.P[1])).area<2e-3 and rot(s.B,-x).intersection(rot(s.blk[-1],-a[-1],s.P[-1])).area<2e-3
                return a if ok else None
            if state(w) is None:
                for k in range(80):
                    w-=.05
                    if state(w) is not None: break
                else: return 'jam %.1f'%q
            go=0
            while state(w+step) is not None:
                w+=step; go+=step
                if go>90: return 'free %.1f'%q
            for _ in range(7):
                step/=2
                if state(w+step) is not None: w+=step
            a=state(w); out.append((q,w,a[1],a[-1]))
        return out[2*n:]
def test(v={},draw=None):
    m=M(v); t=m.run()
    if isinstance(t,str): return [t]
    turn=max(x[1] for x in t)-min(x[1] for x in t); bad=[]
    per=t[-1][1]-t[0][1]; j=[(round(b[0],2),round(b[1]-a[1],1)) for a,b in zip(t,t[1:]) if b[1]-a[1]>3]
    if draw is not None: print(round(turn,1),j,'arms',round(min(x[2] for x in t),2),round(max(x[2] for x in t),2),round(min(x[3] for x in t),2),{k:round(m.f[k],1) for k in('HOLD','CRANK')})
    if len(j)!=2 or any(abs(x-60)>4 for _,x in j): bad.append('steps %s'%j)
    if draw is not None:
        from PIL import Image; ims=[]
        for i in draw:
            q,w,a,b=t[i]; g=[(rot(m.F,-w),(201,162,74,255)),(rot(m.B,-w),(160,110,40,170)),(rot(m.pins,-w),(170,60,50,255))]
            for k,x in ((1,a),(-1,b)): g+= [(rot(m.blk[k],k*x,m.P[k]),(90,60,150,255)),(rot(m.fin[k],k*x,m.P[k]),(90,110,150,255)),(Point(*m.P[k]).buffer(2),(0,0,0,255))]
            picture(g,S_+'c.png',600); ims.append(Image.open(S_+'c.png').copy())
        o=Image.new('RGB',(600*len(ims),600)); [o.paste(im,(600*j,0)) for j,im in enumerate(ims)]; o.save(S_+'v.png')
    return bad
if __name__=='__main__':
    print(test({},[0,18,40])); c=Counter()
    for v in samples('gravity-escapement',int(sys.argv[1]),3):
        x=test(v); c.update(['bad' if x else 'ok'])
        if x and c['bad']<6: print(x,*[f"{k}={v[k]}" for k in ("drop_height","leg_length","lift","lock","pin_dia","apart","leg_width","bore")])
    print(c)
