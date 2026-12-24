from flat25 import *
import sys
S='watch-seals'
def test(v={}):
    f=parts(S,v); bad=[]
    if f['COIL']-f['WIRE']/2<f['SHAFT']+.3: bad.append('spring on shaft')
    if (f['ROD']+f['CAVE'])/2-f['THIN']/2<f['ROD']+.15: bad.append(('valve spring',f['ROD'],f['CAVE'],f['THIN']))
    if f['LONG']-f['lift']<(f['WINDS']+1)*f['THIN']: bad.append(('valve solid',f['LONG'],f['WINDS'],f['THIN']))
    if (f['LONG']-f['THIN'])/f['WINDS']<1.15*f['THIN']: bad.append('valve coils touch')
    if (f['CAP']-f['WIRE'])/f['COILS']<1.15*f['WIRE']: bad.append('button coils touch')
    if .72*f['SHAFT']<.8 or .7*f['ROD']<.6: bad.append(('thin neck',.7*f['ROD']))
    if f['VR']-f['seal']<f['GUIDE']+.4: bad.append(('valve seat',f['VR']-f['seal'],f['GUIDE']))
    if -.4*f['wall']-f['travel']<-f['wall']+.6: bad.append('ring leaves')
    if f['MALE']-f['STEM']-f['RING']<.7: bad.append('tube thin')
    if f['SHAFT']-f['RING']+f['play']<.8: bad.append('button neck')
    if f['CAVE']-.5<.7*f['ROD']+.8: bad.append('clip')
    if f['ROD']<.8: bad.append('rod')
    if f['crown_long']+2.3<f['CEILING']+1.5: bad.append('cap')
    if f['crown_dia']*.47<f['FEMALE']+1: bad.append('crown wall')
    return bad
if __name__=='__main__':
    print(test(),test(dict(wall=36,travel=8,lift=4)),test(dict(stem_dia=2,tube_dia=8,crown_dia=16,pitch=2))); n=0
    for v in samples(S,80,1):
        b=test(v)
        if b: n+=1; print(b,v)
    print('bad',n)
