from flat25 import *
import sys
S='electric-balance'; SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def run_(f,n=40):
    """The balance rocks the lever; the wheel stays where it is left and is only pushed. -> its place after each position."""
    W=(0,-f['AWAY']); w=f['index_wheel']().shadow(); le=f['index_lever']().shadow(); half=math.degrees(f['HALF']); a=0.0; out=[]
    th=[half*math.cos(math.pi*i/n) for i in range(2*n)]
    for lap in range(2):
        for t in th:
            q=affinity.rotate(le,t,origin=(0,0)); hit=lambda x: affinity.rotate(w,-x,origin=W).intersection(q).area>1e-3
            k=0
            while hit(a):
                a+=f['STEP']/60; k+=1
                if k>60: return None
            if lap: out.append((t,a))
    return out
def test(v={},draw=False):
    f=parts(S,v); M=('coil_balance','drive_roller','index_lever','index_wheel','field_yoke','contact_spring'); at={}
    bad=[]
    if f['AWAY']+f['R']>9e9: bad.append('far')
    le=f['index_lever'](); wh=f['index_wheel']()
    if draw: show({'l':le,'w':wh,'r':f['drive_roller'](),'c':f['contact_spring']()},SCR+'v.png')
    for n in M[1:4]:
        if n!='drive_roller' and f[n]().shadow().geom_type!='Polygon': bad.append(n)
    r=run_(f)
    if r is None: return bad+['jams']
    n=len(r)//2; s=f['STEP']; one=(r[n-1][1]-r[0][1])/s; two=(r[-1][1]-r[n][1])/s; all_=(r[-1][1]-r[0][1])/s
    if abs(one+two-1)>.06 or min(one,two)<.38: bad.append(('steps',round(one,2),round(two,2),round(f['SPAN'],1)))
    return bad
if __name__=='__main__':
    print(test({},True),test(dict(wheel_dia=70,teeth=36,fork_length=58,pin_dia=5,balance_dia=130,rim=6,thickness=3.5,bore=5,gap=1.5))); n=0
    for v in samples(S,int(sys.argv[1]),int(sys.argv[2])):
        b=test(v)
        if b: n+=1; print(b[:4],v)
    print('bad',n)
