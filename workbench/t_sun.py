from flat25 import *
import sys
S='sun-cams'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def level(s,z): return unary_union([p for p,a,b in s.l if a<z<b])
def test(v={},draw=False):
    f=parts(S,v); le=f['sun_lever'](); K=f['PIVOT']; bad=[]; T=f['thickness']/2; L=le.shadow(); fin=level(le,T)
    if draw: show({'c':f['sunset_cam'](),'l':L25([(rot(p,f['level'](f['share'](2,0)),K),a,b) for p,a,b in le.l]),'s':f['hour_scale']()},SCR+'v.png')
    for sc in ('minute_scale','hour_scale'):
        for a in (-.5,0,.5):
            if common(L25([(rot(p,a*f['swing'],K),x,y) for p,x,y in le.l]),f[sc]())>.02: bad.append(sc)
    for kind in (0,1,2):
        c=level(f['year_cam'](kind),T); lo,hi=[],[]
        for i in range(24):
            d=365*i/24; q=rot(c,-360*d/365); u=f['share'](kind,d); w=f['level'](u); lo.append(u)
            if not 0<=u<=1: bad.append((kind,'off scale',round(d),round(u,2)))
            hit=lambda a: q.intersection(rot(fin,a,K)).area>1e-3
            a=f['swing']; 
            while a>-f['swing'] and not hit(a): a-=.2
            if abs(a-w)>.25: bad.append((kind,'day',round(d),'off',round(a-w,2)))
            if q.intersection(rot(L,w,K)).area>0 and False: pass
    return bad[:5]
if __name__=='__main__':
    f=parts(S,{}); e=[f['equation'](d) for d in range(365)]; print('equation',round(min(e),1),e.index(min(e)),round(max(e),1),e.index(max(e)),'half days lat 20:',round(f['half_day'](171)*2,2),round(f['half_day'](354)*2,2),round(f['half_day'](79)*2,2))
    print(test({},True),test(dict(latitude=40,hour_span=5)),test(dict(latitude=-35,hour_span=5))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: n+=1; print(b[:4],{k:v[k] for k in ('latitude','hour_span','low_dia','arm','pointer','swing','nose','bore')})
    print('bad',n)
