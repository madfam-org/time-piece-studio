from flat25 import *
import sys
SCR='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
f=parts('sky-dial',{}); import law
# check: altitude from the plate agrees with the formula for every star, at 21:00 on 1 January
H=21.0; lst=(6.66+H)%24; hz=poly(f['horizon']()); phi=math.radians(20); bad=0
for h,d,m in f['STARS']:
    ha=math.radians(15*(lst-h)); alt=math.degrees(math.asin(math.sin(phi)*math.sin(math.radians(d))+math.cos(phi)*math.cos(math.radians(d))*math.cos(ha)))
    r=f['away'](d); a=math.radians(90-15*h+15*lst); p=Point(r*math.cos(a),r*math.sin(a)); inside=hz.contains(p)
    if inside!=(alt>0) and abs(alt)>.5 and r<f['SKY']-1: bad+=1; print('star',h,d,round(alt,1),inside)
print('wrong',bad)
s=f['star_disc'](); show({'s':s.at(a=15*lst),'p':f['horizon_plate']()},SCR+'v.png'); print(clashes({'s':s,'p':f['horizon_plate']()}))
for v in samples('sky-dial',int(sys.argv[1]),1):
    f=parts('sky-dial',v); b=clashes({'s':f['star_disc'](),'p':f['horizon_plate']()}); u=f['horizon_plate']().shadow()
    if b or u.geom_type!='Polygon': print(b,u.geom_type,v)
