from t_det import *
v={}; f=family('detent-escapement',v); W,place,stone,roll,lift,up,piv,jewel,bar=model(f)
print({k:round(f[k],2) for k in('CENTRE','MEET','AT','ASIDE','LINE','END','OVER','ALONG','REACH')},[(q,round(lift(q),2)) for q in range(-14,24,3)])
Z=Point(8,f['R']).buffer(62); ims=[]
for i,(q,a) in enumerate(((-20,0),(2,0),(8,3),(25,12))):
    d=lift(q); print(q,'roll',round(rot(W,-a).intersection(up(roll,q)).area,3),'stone',round(rot(W,-a).intersection(place(rot(stone,-d,piv))).area,3))
    picture([(rot(W,-a).intersection(Z),(201,162,74,255)),(up(roll,q),(120,140,170,150)),(up(jewel,q),(170,60,50,255)),(place(rot(bar,-d,piv)),(90,110,150,255)),(place(rot(stone,-d,piv)),(170,60,50,255))],S_+f'd{i}.png',600)
from PIL import Image
o=Image.new('RGB',(1200,1200),'white')
for i in range(4): o.paste(Image.open(S_+f'd{i}.png'),((i%2)*600,(i//2)*600))
o.save(S_+'v.png')
