from flat25 import *
import sys, calendar, datetime
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
S='perpetual-calendar'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
N=('date_star','month_wheel','grand_lever','month_pawl','night_wheel','date_jumper','month_jumper')
def test(v={},draw=None,years=True):
    f=parts(S,v); at={k:f[k]() for k in N}; bad=clashes(at)
    if draw: show(at,SCR+draw)
    T=f['thickness']/2; z=[q+T for q in f['Z']]; U=f['U']; P=f['PIVOT']; p=f['PITCH']; O=(0,0); M=f['MONTH']
    # 1 the night finger moves the date one point
    g=level(at['date_star'],z[0]); fin=level(at['night_wheel'],z[0]); 
    t=jumps(lambda a:rot(g,a),0,lambda b:rot(fin,b,f['NIGHT']),sweep_(180,95,f['NIGHT_REACH'],1.6*U),p,-1)
    if t[-1] is None or abs(t[-1]/p+1)>.01: bad.append(('date',t[-1]))
    # 2 the date's own finger moves the months one point as 31 becomes 1 (from +pitch to 0), and only then
    mf=level(at['date_star'],z[1]); ms=level(at['month_wheel'],z[1]); 
    t=jumps(lambda a:rot(ms,a,M),0,lambda b:rot(mf,b),[p*(1-i/300) for i in range(301)],7.5,1)
    if t[-1] is None or abs(t[-1]/7.5-1)>.01: bad.append(('month',t[-1]))
    for d in range(2,32):
        if rot(mf,-p*(d-1)).intersection(ms).area>1e-3: bad.append(('month finger rests in star, day',d))
    # 3 the lever's peg: at each month, the turn at which it lies on the edge
    cam=level(at['month_wheel'],z[2]); peg=Point(*f['BEAK']).buffer(f['PEG']/2,48)
    def rest(cam):
        lo,hi=-14.,0.
        if rot(peg,0,P).intersection(cam).area>1e-4: return None
        a=0.
        while a>-14 and rot(peg,a-.05,P).intersection(cam).area<2e-3*U*U: a-=.05
        return a
    need=[f['lacking'](k//12,k%12,True) for k in range(48)]; rests=[rest(rot(cam,-7.5*k*-1*-1,M)) for k in range(48)]
    for k in range(48):
        if rests[k] is None or abs(rests[k]-f['BACK'][need[k]])>.12: bad.append(('peg',k,rests[k],round(f['BACK'][need[k]],2)))
    # 4 the pawl: does it take the step with it, from each place
    sn=level(at['date_star'],z[2]); H=f['HINGE']; L=f['PAWL']; nose=f['NOSE']/2; tip0=f['nose_at'](0.)
    base=math.degrees(math.atan2(tip0[1]-H[1],tip0[0]-H[0]))
    def fall(turn,day):                                  # carried back from the end of the stroke, always pressed on the snail
        r=rot(sn,-p*(day-1)); a=base+40
        for i in range(61):
            h=f['swung'](H,turn*i/60); q=lambda a: (h[0]+L*math.cos(math.radians(a)),h[1]+L*math.sin(math.radians(a)))
            on=lambda a: Point(*q(a)).buffer(nose,16).intersection(r).area>2e-3*U*U
            while on(a): a+=.4
            while a>base-60 and not on(a-.4): a-=.4
        return q(a)
    def evening(k,day):                                 # the date after the lever's stroke, for a rest at `k` lacking
        turn=f['BACK'][k]; x,y=fall(turn,day); ang=math.degrees(math.atan2(y,x)); step=f['END_ANGLE']+(31-day)*p; behind=(ang-step+180)%360-180
        return 31 if (31-day)*p<60 and 0<behind<5*p and math.hypot(x,y)<f['HIGH'] else day
    tab={(k,d):evening(k,d) for k in range(4) for d in range(1,32)}
    for (k,d),r in tab.items():
        want=31 if d>=31-k else d
        if d<=31-k and r!=want: bad.append(('pawl',k,d,r))
    if years and not bad:
        day,m,n=datetime.date(2025,1,1),0,1; wrong=0
        for _ in range(1461):
            n=tab[need[m],n]; n+=1
            if n>31: n=1; m=(m+1)%48
            day+=datetime.timedelta(1); wrong+=(n!=day.day or m!=((day.year-2025)*12+day.month-1)%48)
        if wrong: bad.append(('days wrong',wrong))
        elif draw: print('1461 days right')
    # 5 the lever against the night cam all day
    nc=level(at['night_wheel'],z[2]); tail=Point(*f['TAIL']).buffer(f['PEG']/2,48)
    if not nc.is_valid or nc.geom_type!='Polygon': bad.append('cam shape')
    for i in range(48):
        a=f['lever_at'](i/48); x=rot(tail,a,P).intersection(rot(nc,360*i/48,f['NIGHT'])).area
        if x>.02*U*U: bad.append(('night cam',i,round(x,3)))
    # 6 the lever swung back clears everything on its levels
    for k in range(4):
        lv={**at,'grand_lever':L25([(rot(q,f['BACK'][k],P),a,b) for q,a,b in at['grand_lever'].l])}; lv.pop('month_pawl'); lv.pop('month_wheel'); lv.pop('night_wheel')
        bad+=[('back',k,c) for c in clashes(lv)]
    return bad
if __name__=='__main__':
    print(test({},'pc.png')); print(test(dict(star_dia=128,thickness=4,gap=.8,bore=8,blade=2.2,screw_dia=5,play=.4)))
    for v in samples(S,int(sys.argv[1]),2):
        b=test(v)
        if b: print(b[:4],v)
