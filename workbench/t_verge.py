from law import *
import sys
def side(f, turn, stage=0):
    """teeth of one side as a rack moving toward +u, tips up at height 0 = tip level; flag hangs from axis at height ABOVE"""
S='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def model(v={}):
    f=family('verge-escapement',v); P=f['PITCH']; h=f['tooth_height']; land=min(.12*P,1.2); lean=.18*h; n=f['teeth']
    # wheel seen from outside; clockwise from +z. On +y side of the wheel (gap built at y=+RING, x from 0 to P): clockwise there moves toward +x
    T=lambda k:[(k*P,-h-3),(k*P,0),(k*P+land,0),(k*P+land+lean,-h),((k+1)*P-.0,-h-3)]
    # tooth k: solid from slope end of gap k-1 to land; gap k: from land(top) slanting to land+lean at band, floor .12P, then rising to (P,0)
    solid=lambda k:[(k*P+land,0),(k*P+land+lean,-h),(k*P+land+lean+.12*P,-h),((k+1)*P,0),((k+1)*P,-h-3),(k*P,-h-3),(k*P,0)]
    rack=unary_union([poly(solid(k)) for k in range(-4,5)])
    L=f['flag_length'](); b=min(f['thickness'],.5*f['staff_dia']); H=f['ABOVE']
    flag=poly([(0,0),(L,0),(L,b),(0,b)])
    return f,P,h,rack,flag,L,H,b
f,P,h,rack,flag,L,H,b=model(); print({k:round(x,2) for k,x in dict(P=P,h=h,L=L,H=H,b=b,ang=f['flag_angle'],R=f['RING']).items()})
