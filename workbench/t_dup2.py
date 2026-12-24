from t_dup import *
rows=[]
for v in samples('duplex-escapement',70,11):
    m=test(v); f=family('duplex-escapement',v); rows.append((m or ['ok'],v,f))
for m,v,f in rows:
    if m!=['ok']: print(m,{k:v[k] for k in('teeth','outer_dia','impulse_dia','roller_dia','notch','drop','finger_width')},{k:round(f[k],1) for k in('NEAR','PUSH','FINGER','MEET','GO')}, 'pitch',round(3.14*v['outer_dia']/v['teeth'],1))
print('ok:'); 
for m,v,f in rows:
    if m==['ok']: print(*[v[k] for k in('teeth','outer_dia','impulse_dia','roller_dia','notch','drop','finger_width')],*[round(f[k],1) for k in('NEAR','PUSH','FINGER','MEET','GO')])
