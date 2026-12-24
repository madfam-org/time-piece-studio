from flat25 import *
import sys, numpy as np
from t_chro import at_level, rot, area, SCR
S='repeater-works'; RACKS=('hour_rack','quarter_rack','minute_rack'); N=('quarter_snail','minute_snail')+RACKS+('drive_arbor','low_hammer','high_hammer','push_lever')
class Rep:
    def __init__(s,v={}):
        f=s.f=parts(S,v); s.T,s.LV=f['T'],f['LEVEL']; s.g={n:f[n]() for n in N}; P=s.P=f['POST']
        hs=parts('striking-works',dict(snail_dia=2*f['R'],post_dia=f['post_dia'],play=f['play'],thickness=f['thickness'],gap=f['gap'])); s.hs=at_level(hs['hour_snail'](),s.T/2)
        s.after=dict(hour_rack=0.0,quarter_rack=f['AFTER_Q'],minute_rack=f['AFTER_M'])
        lv=lambda n,k: at_level(s.g[n],k*s.LV+s.T/2)
        s.beaks=dict(hour_rack=at_level(s.g['hour_rack'],-s.LV+s.T/2),quarter_rack=lv('quarter_rack',0),minute_rack=lv('minute_rack',2))
        s.rows=dict(low_hammer=[('hour_rack',lv('hour_rack',0)),('quarter_rack',lv('quarter_rack',1))],high_hammer=[('quarter_rack',lv('quarter_rack',2)),('minute_rack',lv('minute_rack',3))])
        s.nose=dict(low_hammer=[lv('low_hammer',k) for k in (0,1)],high_hammer=[lv('high_hammer',k) for k in (2,3)])
        s.sn=(lv('quarter_snail',0),lv('minute_snail',2)); s.arb=at_level(s.g['drive_arbor'],s.T/2); s.hubs={n:lv(n,k) for n,k in zip(RACKS,(0,1,3))}
    def hsn(s,h): return rot(rot(s.hs,-30.0*(h-12)),s.f['FAR_HOUR'],s.P)
    def fall(s,h,m):
        """-> how far each rack is turned from home when its beak lies on its snail, and the steps that is."""
        f=s.f; out={}; w=-6.0*m
        for n,sn,st,k in zip(RACKS,(s.hsn(h%12 or 12),rot(s.sn[0],w),rot(s.sn[1],w)),(f['HOURS'],f['QUARTERS'],f['MINUTES']),(h%12 or 12,m//15,m%15)):
            r0=f['HOME']-s.after[n]; r=r0 if area(rot(s.beaks[n],-r0,s.P),sn)>1e-3 else 0.0
            while area(rot(s.beaks[n],r-r0-.05,s.P),sn)<1e-3 and r>-40: r-=.05
            out[n]=(r-r0,-r/st,k)
        return out
    def ring(s,h,m,step=.3,keep=False):
        """Bring the arbor home and count the blows. -> [(hammer, arbor angle)]"""
        f=s.f; low={n:x[0] for n,x in s.fall(h,m).items()}; H=f['HAMMERS']; lift=dict(low_hammer=0.0,high_hammer=0.0); top=dict(lift); blows=[]; hist=[]; psi=f['BACK']
        while psi<f['HOME']:
            at={n:max(low[n],psi-f['HOME']) for n in RACKS}
            for ham in lift:
                rows=[rot(row,at[n],s.P).intersection(Point(f['TIP']).buffer(.3*f['R'])) for n,row in s.rows[ham]]
                hit=lambda q: any(area(rot(nz,q,H),r)>5e-4 for r,nz in zip(rows,s.nose[ham])); q=lift[ham]
                while hit(q) and q>-25: q-=.1
                if q<=-25: return [('jam',ham,round(psi,1))],hist
                while q<0 and not hit(min(0,q+.1)): q=min(0,q+.1)
                top[ham]=min(top[ham],q)
                if top[ham]<-3 and q>top[ham]*.45: blows.append((ham[0],round(psi,1))); top[ham]=0.0
                lift[ham]=q
            if keep: hist.append((psi,dict(at),dict(lift)))
            psi+=step
        return blows,hist
def test(v={},draw=None,times=((12,59),(1,0),(6,14),(3,31)),every=1):
    s=Rep(v); f=s.f; bad=clashes(s.g)
    if draw: show(s.g,SCR+draw+'.png',1500)
    for m in range(0,60,every):                          # every beak falls on its own step
        for n,(r,got,k) in s.fall(m%12 or 12,m).items():
            if abs(got-k-f['LAND'][n[0]])>.08: bad.append(('step',n,m,round(got,2),k))
    for h,m in times:
        b,_=s.ring(h,m)
        w=''.join(x[0] for x in b) if not b or b[0][0]!='jam' else str(b); q=m//15; want='l'*h+'hl'*q+'h'*(m%15)
        if w!=want: bad.append((h,m,w))
    for n in RACKS:                                      # the ridge fits in every hub at every angle it can have
        home=f['HOME']-s.after[n]
        for psi in np.linspace(f['BACK'],f['HOME'],12):
            for r in (0.0,-home,-home-12*f['HOURS']):
                a=max(r,psi-f['HOME']); u=area(rot(s.arb,psi-f['HOME'],s.P),rot(s.hubs[n],a,s.P))
                if u>.02: bad.append(('ridge',n,round(psi),round(a),round(u,2)))
    return bad[:7]
if __name__=='__main__':
    print(test({},'k'))
    if len(sys.argv)>1:
        n=0
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v,times=((12,59),(7,20)),every=7)
            if b: n+=1; print(b,v)
        print('bad',n)
