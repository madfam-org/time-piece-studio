from flat25 import *
import sys
S='moon-phase'
def test(v={},draw=False):
    f=parts(S,v); n=f['moon_teeth']; pit=360/n
    at={k:f[k]() for k in ('moon_disc','moon_cover','moon_jumper','moon_driver')}
    if draw: show({k:at[k] for k in at if k!='moon_cover'},SCR+'v.png')
    bad=clashes(at)
    d=at['moon_disc'].shadow(); drv0=at['moon_driver'].at(-f['FINGER_X']).shadow(); w=max(.3*f['STEP'],.8)
    star=lambda a: affinity.rotate(d,a,origin=(0,0)); dr=lambda b: affinity.translate(affinity.rotate(drv0,b,origin=(0,0)),f['FINGER_X'],0)
    h=math.degrees(math.asin(min(1,f['TIP']*math.sin(.7*2*math.pi/n)/f['finger_reach'])))+20
    t=jumps(star,0,dr,sweep_(180,min(h,110),f['finger_reach'],w),pit)
    if t[-1] is None or abs(t[-1]/pit+1)>.01: bad.append(('jump',t[-1] and round(t[-1]/pit,2)))
    j=at['moon_jumper'].shadow()
    return bad
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
if __name__=='__main__':
    print(test({},True)); print(test({'moon_teeth':135,'disc_dia':160,'moon_dia':46,'finger_reach':32})); n=0
    for v in samples(S,int(sys.argv[1]),4):
        v['moon_teeth']=59 if v['moon_teeth']<97 else 135
        b=test(v)
        if b: n+=1; print(b,v)
    print('bad',n)
