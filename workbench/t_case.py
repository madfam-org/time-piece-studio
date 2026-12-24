from flat25 import *
import sys
S='watch-case'
def test(v={},draw=None):
    f=parts(S,v); bad=[]
    if not f['OPEN']<f['BORE']<f['SKIRT_IN']<f['MALE']<f['FEMALE']<f['GROOVE']<f['FLANGE']<=f['R']-.8: bad.append(('round radii',f['FLANGE'],f['R']))
    if f['HOLD']>f['R']-2.5: bad.append(('glass near edge',f['HOLD'],f['R']))
    for w,a in f['ports']():
        if f['flat_at'](w)<f['FEMALE']+1.5: bad.append(('flat too deep',f['flat_at'](w),f['FEMALE']))
    if f['WINDOW'][0]<.25*f['square_wide']: bad.append(('window',f['WINDOW']))
    c=poly(f['octagon'](0)); r=poly(f['octagon'](f['GASKET']+1.2)); 
    if not(c.is_valid and r.is_valid) or min(p[0]+p[1] for p in f['octagon'](0)[:2])<.4*(f['SX']+f['SY']): bad.append('octagon')
    if f['SHEET'][0]>f['SX']-2: bad.append(('sheet',f['SHEET'],f['SX']))
    x=f['strap_width']/2+f['lug']
    if draw:
        g={n:f[n]() for n in ('square_back','square_seal')}; show(g,SCR+draw+'.png',800)
    return bad
from t_chro import SCR
if __name__=='__main__':
    print(test({},'k'),[test(p) for p in (dict(case_dia=196,below=52,glass=9,seal=3,valve_dia=14,back=7),dict(case_dia=184,below=60,buttons=1,stem_down=24),dict(square_wide=150,square_long=170,below=36,above=6,stem_down=16,tube_dia=8,pitch=3))])
    n=0
    for v in samples(S,40,1):
        b=test(v)
        if b: n+=1; print(b,v)
    print('bad',n)
