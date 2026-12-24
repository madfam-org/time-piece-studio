from flat25 import *
import sys
S='chronograph-works'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
area=lambda a,b: a.intersection(b).area
def at_level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
def test(v={},draw=None):
    f=parts(S,v); N=[m for m in ('chrono_wheel','minute_wheel','minute_jumper','clutch_lever','brake_lever','reset_hammer','column_wheel','column_jumper','push_lever','push_pawl')]+(['flyback_slide'] if v.get('flyback') else [])
    at={n:f[n]() for n in N}; T,LV=f['T'],f['LEVEL']; bad=[]
    if f['cam_type']: at.pop('push_pawl')   # cam: no pawl
    drive=f['clutch_wheel'](); D,J=f['DRIVE'],f['JOIN']; n=f['SMALL']; te=f['teeth']; R=f['R']
    # the driving wheel, and the one it always turns: find its phase
    base=drive.translate((-D[0],-D[1],0))
    def phase(center, other, tries=48):
        best=None
        for i in range(tries):
            a=360/n*i/tries; g=base.at(center[0],center[1],a); c=sum(area(at_level(g,T/2),at_level(o,T/2)) for o in other)
            if best is None or c<best[0]: best=(c,a)
        return best
    at['drive']=drive; c,a=phase(J,[drive]); at['join']=base.at(J[0],J[1],a)
    if c>1e-3: bad.append(('small wheels',round(c,3)))
    for k,g in at.items():
        for q in {(a+b)/2 for _,a,b in g.l}:
            if k!='chrono_wheel' and at_level(g,q).geom_type!='Polygon': bad.append(('pieces',k,q)); break
    bad+=[c for c in clashes(at)]
    if draw: show(at,SCR+draw+'0.png',1300); show({k:at[k] for k in ('column_wheel','column_jumper','push_pawl','push_lever') if k in at},SCR+draw+'2.png',800)
    # run: switch one step on, hammer and brake off, clutch in
    C=f['SWITCH']; lev={'clutch_lever':(D,-1,-LV+T/2),'brake_lever':(f['BRAKE'],-1,T/2),'reset_hammer':(f['HAMMER'],-1,LV+T/2)}
    sh={k:at_level(at[k],z) for k,(_,_,z) in lev.items()}; sw={k:at_level(at['column_wheel'],z) for k,(_,_,z) in lev.items()}
    # travel measured from the lowest place each may take (deg): clutch from -CLUTCH, others from 0 (down) upward
    low={'clutch_lever':-f['CLUTCH'],'brake_lever':0.0,'reset_hammer':0.0}; up={'clutch_lever':1,'brake_lever':-1,'reset_hammer':-1}; top={'clutch_lever':f['CLUTCH'],'brake_lever':f['BRAKING'],'reset_hammer':f['STRIKE']}
    path={k:[] for k in lev}
    turnto=[-i for i in range(0,61,1)] if not f['cam_type'] else [-i for i in range(0,31)]+[-30+i for i in range(1,31)]
    for t in turnto:
        for k,(o,_,z) in lev.items():
            w=rot(sw[k],t,C); d=0.0
            while area(w,rot(sh[k],low[k]+up[k]*d,o))>2e-3 and d<top[k]+3: d+=.1
            if d>top[k]+1.0: bad.append(('jam',k,t,round(d,1))); return bad
            path[k].append(d)
    e={k:(path[k][0],path[k][30],path[k][60]) for k in path}
    w=[('clutch_lever',1,0,1),('brake_lever',0,1,0),('reset_hammer',0,1,0)]
    for k,*u in w:
        if k=='reset_hammer' and f['flyback']: continue
        for x,q in zip(u,e[k]):
            if abs(q-x*top[k])>.6: bad.append(('orders',k,[round(i,2) for i in e[k]],round(top[k],2)))
    if f['flyback']: lev.pop('reset_hammer'); e.pop('reset_hammer'); 
    # running: everything in place
    run=dict(at); run['column_wheel']=at['column_wheel'].translate((-C[0],-C[1],0)).at(C[0],C[1],-30)
    sp=lambda s,o,a: s.translate((-o[0],-o[1],0)).at(o[0],o[1],a)
    for k,(o,_,_) in lev.items(): run[k]=sp(at[k],o,-f['CLUTCH'] if k=='clutch_lever' else -top[k])
    K=f['MESHED']; q=360/te
    # mesh of join with both wheels at four phases
    worst=0
    for i in range(6):
        dr=base.at(D[0],D[1],i*7.3); g0=at_level(dr,T/2); ch=at_level(at['chrono_wheel'],T/2); best=None
        for j in range(60):
            g=at_level(base.at(K[0],K[1],360/n*j/60),T/2); c=area(g,g0)
            if c<1e-3:
                # is there a place for the seconds wheel?
                m=min(area(rot(ch,q*x/24),g) for x in range(24)); best=m if best is None else min(best,m)
        worst=max(worst,9 if best is None else best)
    if worst>1e-3: bad.append(('mesh',round(worst,3)))
    ch=at['chrono_wheel']; join=None
    for j in range(60):
        g=base.at(K[0],K[1],360/n*j/60)
        if area(at_level(g,T/2),at_level(drive,T/2))<1e-3: join=g; break
    if join:
        for x in range(24):
            c2=ch.at(0,0,q*x/24)
            if area(at_level(c2,T/2),at_level(join,T/2))<1e-3: run['chrono_wheel']=c2; break
        run['join']=join
    if f['flyback']: run['reset_hammer']=sp(at['reset_hammer'],f['HAMMER'],-f['STRIKE'])
    bad+=[('run',)+c for c in clashes(run)]
    if draw: show(run,SCR+draw+'1.png',1300)
    if f['flyback']:
        run['reset_hammer']=sp(at['reset_hammer'],f['HAMMER'],-f['STRIKE']); bad+=[('fly',)+c for c in clashes(run)]
        zz=LV+T/2; sl=at_level(at['flyback_slide'],zz); cl=at_level(at['clutch_lever'],zz); hm=at_level(at['reset_hammer'],zz); ca=-f['CLUTCH']; ha=-f['STRIKE']; met=None; y=0.0; top_=1.02*(f['LIFT']+f['HAMMER_END'][1]-f['END_LOW'][1]+.06*R)
        while y<top_ and ha<-.05:
            s_=affinity.translate(sl,0,y)
            while area(s_,rot(cl,ca,D))>1e-3: ca+=.05
            while area(s_,rot(hm,ha,f['HAMMER']))>1e-3: ha+=.05
            if ha>-f['STRIKE']+.01 and met is None: met=math.hypot(*f['swing'](J,D,ca))-R-f['RK']
            ly=y; y+=.004*R
        if ha<-.1: bad.append(('flyback short',round(ha,2)))
        if met is None or met<0: bad.append(('still in mesh',met))
        end=dict(run,flyback_slide=at['flyback_slide'].translate((0,ly,0)),clutch_lever=sp(at['clutch_lever'],D,ca),reset_hammer=sp(at['reset_hammer'],f['HAMMER'],ha))
        jj=f['swing'](J,D,ca); end['join']=base.at(jj[0],jj[1],phase(jj,[drive])[1]); bad+=[('flown',)+c for c in clashes({k:q for k,q in end.items() if k!='chrono_wheel'},[('minute_wheel','reset_hammer')])]
        if draw: show(end,SCR+draw+'3.png',1300); print('slide goes',round(y/R,3),'R; clutch',round(ca,1))
    # minutes: one turn of the finger moves the star one point
    zz=2*LV+T/2; star=at_level(at['minute_wheel'],zz); fin=at_level(ch,zz).buffer(0); nose=at_level(at['minute_jumper'],zz); M=f['MINUTE']; st=360/f['minutes']
    s=0.0; blade=nose
    for i in range(0,361,1):
        g=rot(fin,-i); k=0
        while area(rot(star,s,M),g)>1e-3 and k<200: s+=st/60; k+=1
        if k==200: bad.append(('star jams',i)); break
        goal=st*round(s/st)
        while abs(goal-s)>1e-6:
            u=s+max(-st/60,min(st/60,goal-s))
            if area(rot(star,u,M),g)>1e-3: break
            s=u
    if abs(s-st)>.01*st: bad.append(('minutes',round(s/st,2)))
    # hammer: every heart goes to zero
    zz=LV+T/2; ham=at_level(at['reset_hammer'],zz); H=f['HAMMER']
    for name,o in (('chrono_wheel',(0,0)),('minute_wheel',M)):
        he=at_level(at[name],zz)
        for a0 in (3,-20,60,-90,140,-165,172,-176):
            a=float(a0); d=f['STRIKE']
            while d>0.02:
                d=max(0.0,d-.2); hh=rot(ham,-d,H); k=0
                while area(hh,rot(he,a,o))>4e-3 and k<400: a-=math.copysign(.25,a); k+=1
                if k==400: bad.append(('heart stuck',name,a0)); break
            if abs(a)>1.2: bad.append(('heart',name,a0,round(a,2)))
    # pawl: a push of one step
    if not f['cam_type']:
        z=-2*LV+T/2; foot=at_level(at['column_wheel'],z); pawl=at_level(at['push_pawl'],z); P=f['PAWL_PIN']; B=f['BUTTON']; s=0.0; an=0.0; jmp=at_level(at['column_jumper'],z)
        STROKE=[i*.5 for i in range(0,61)]; reach=None
        def place(l,t):
            x,y=f['swing'](P,B,-l); return affinity.translate(rot(pawl,t,P),x-P[0],y-P[1])
        for l in STROKE:
            k=0
            def free():
                w=rot(foot,s,C); return next((an+.2*i for i in range(9) if area(w,place(l,an+.2*i))<1e-3),None)     # it may ride up the slope a little
            while free() is None and k<200: s-=.2; k+=1
            an=free() if k<200 else an
            if k==200: bad.append(('pawl jams',l)); break
            while area(rot(foot,s,C),place(l,an-.2))<1e-3 and an>-25: an-=.2
            if s<=-(26-math.degrees(math.atan2(f['REST'][1],f['REST'][0])))-2.5 and reach is None: reach=l
            if s<=-29.5: break
        if reach is None: bad.append(('pawl reach',round(s,1),round(an,1)))
        else:
            s=-30.0
            for l2 in [reach*(1-i/40) for i in range(41)]:
                k=0
                while area(rot(foot,s,C),place(l2,an))>1e-3 and k<300: an+=.2; k+=1
                if k==300: bad.append(('pawl return',l2)); break
            if draw: print('push',reach,'pawl swings to',round(an,1))
    return bad
def about(o,a): r=math.radians(a); return (o[0]-o[0]*math.cos(r)+o[1]*math.sin(r), o[1]-o[0]*math.sin(r)-o[1]*math.cos(r), 0, a)
def story(v={}):
    """The whole round as places: start (0-7), running (8-15), stop (16-23), zero (24-31). -> [{part: (x, y, z, degrees)}]"""
    f=parts(S,v); T,LV=f['T'],f['LEVEL']; C,D,J,K,P,B,H,M=(f[k] for k in ('SWITCH','DRIVE','JOIN','MESHED','PAWL_PIN','BUTTON','HAMMER','MINUTE'))
    g={n:f[n]() for n in ('chrono_wheel','minute_wheel','clutch_lever','brake_lever','reset_hammer','column_wheel','push_pawl','clutch_wheel')}
    base=at_level(g['clutch_wheel'].translate((-D[0],-D[1],0)),T/2); ch=at_level(g['chrono_wheel'],T/2); n=f['SMALL']; te=f['teeth']; put=lambda q,o,a: affinity.translate(rot(q,a),*o)
    def phase(q,o,other,step,near=0.0):
        s=[(area(put(q,o,near+step*i/60),other),abs(i),near+step*i/60) for i in range(-30,31)]; m=min(s)[0]; return min((x for x in s if x[0]<=m+1e-6),key=lambda x:x[1])[2]
    lev=dict(clutch_lever=(D,-LV+T/2,-f['CLUTCH'],1,f['CLUTCH']),brake_lever=(f['BRAKE'],T/2,0.0,-1,f['BRAKING']),reset_hammer=(H,LV+T/2,0.0,-1,f['STRIKE']))
    def follow(s):
        out={}
        for k,(o,z,low,up,top) in lev.items():
            w=rot(at_level(g['column_wheel'],z),s,C); q=at_level(g[k],z); d=0.0
            while area(w,rot(q,low+up*d,o))>1e-3 and d<top+3: d+=.05
            out[k]=about(o,low+up*(d+.03))
        return out
    z=-2*LV+T/2; foot=at_level(g['column_wheel'],z); pawl=at_level(g['push_pawl'],z)
    def place(l,t): x,y=f['swing'](P,B,-l); return affinity.translate(rot(pawl,t,P),x-P[0],y-P[1])
    push=[]; s=an=0.0
    for l in [i*.5 for i in range(60)]:
        while True:
            w=rot(foot,s,C); q=next((an+.2*i for i in range(9) if area(w,place(l,an+.2*i))<1e-3),None)
            if q is not None: an=q+.05; break
            s-=.2
        while area(rot(foot,s,C),place(l,an-.2))<1e-3 and an>-25: an-=.2
        push.append((l,an,s))
        if s<-20.5: break
    out=[]; home=about((0,0),0)
    def pawls(l,an):
        x,y=f['swing'](P,B,-l); a=about(P,an); return dict(push_lever=about(B,-l),push_pawl=(a[0]+x-P[0],a[1]+y-P[1],0,an))
    dv=0.0; jk=phase(base,J,put(base,D,0),360/n)
    kk=phase(base,K,put(base,D,0),360/n); cc=phase(ch,(0,0),put(base,K,kk),360/te)
    for part in (0,2):
        for i in range(8):
            l,an,s=push[round(i*(len(push)-1)/7)]; s-=15.0*part
            f_=follow(s)
            if part: f_['reset_hammer']=about(H,-f['STRIKE'])
            if part: k=f_['clutch_lever'][3]+f['CLUTCH']; o=f['swing'](K,D,k); here=dict(join=(*o,0,phase(base,o,put(base,D,dv),360/n,kk)),chrono_wheel=about((0,0),cc))
            else: k=f_['clutch_lever'][3]; o=f['swing'](J,D,k); here=dict(join=(*o,0,phase(base,o,put(base,D,0),360/n,jk)),chrono_wheel=about((0,0),cc if k<-.9*f['CLUTCH'] else 0))
            out.append(dict(f_,column_wheel=about(C,s),drive=(*D,0,dv),minute_wheel=home,**here,**pawls(l,an)))
        if part: break
        for i in range(8):
            dv=-360/n*(i/8+1); kk=phase(base,K,put(base,D,dv),360/n,kk+360/n/8); cc=phase(ch,(0,0),put(base,K,kk),360/te,cc-360/te/8)
            out.append(dict(follow(-30),column_wheel=about(C,-30),drive=(*D,0,dv),join=(*K,0,kk),chrono_wheel=about((0,0),cc),minute_wheel=home,**pawls(0,0)))
    zz=LV+T/2; ham=at_level(g['reset_hammer'],zz); hs=[(at_level(g['chrono_wheel'],zz),(0,0)),(at_level(g['minute_wheel'],zz),M)]; an=[-100.0,3*360.0/f['minutes']]; off=follow(-60); r=[]
    d=f['STRIKE']
    while d>=0:
        for i,(he,o) in enumerate(hs):
            while area(rot(ham,-d,H),rot(he,an[i],o))>1e-3 and abs(an[i])>.1: an[i]-=math.copysign(.1,an[i])
        r.append((d,*an)); d-=.1
    r.append((0.0,0.0,0.0))
    for i in range(8):
        d,a,b=r[round(i*(len(r)-1)/7)]
        out.append(dict(off,reset_hammer=about(H,-d),brake_lever=about(f['BRAKE'],-2.0),column_wheel=about(C,-60),drive=(*D,0,dv),join=(*J,0,phase(base,J,put(base,D,dv),360/n)),chrono_wheel=about((0,0),a),minute_wheel=about(M,b),**pawls(0,0)))
    return out
if __name__=='__main__':
    print(test({},'c')); print(test(dict(cam_type=1),'d')); print(test(dict(flyback=1),'f')); print(test(dict(wheel_dia=160,teeth=120,thickness=5,gap=1,post_dia=5,play=.3))); n=0
    if len(sys.argv)>1:
        for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
            b=test(v)
            if b: n+=1; print(b[:4],v)
        print('bad',n)
