import sys; from t_coax import *
for v in samples('coaxial-escapement',14,int(sys.argv[1])):
    m=test(v,n=80); print('BAD ' if m else 'ok  ',m[0][:7] if m else '-',v['teeth'],'drop',v['drop'],'lock/s %.3f'%(v['lock']/v['swing']),'bl/s %.2f'%(v['balance_lift']/v['swing']),'r/o %.3f'%(v['roller_dia']/v['outer_dia']),'pin %.3f'%(v['pin_dia']/v['outer_dia']),'play %.2f'%(v['play']/v['pin_dia']),'sw',v['swing'],flush=True)
