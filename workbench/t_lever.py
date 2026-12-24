import sys; from law import *
def setup(over=None):
    f=family('lever-escapement',over); w=poly(f['wheel_points']()); D=f['D']; st=[poly(s) for s in f['stones']()]
    body=unary_union(st)
    at=lambda th: affinity.translate(affinity.rotate(body,-th,origin=(0,0)),0,D)
    return f,w,at
if __name__=='__main__':
    f,w,at=setup(); A=f['swing']/2; t=cycle(w,at,swing(A,80)); print('turn per swing',t[-1][1]-t[0][1], 'drops',jumps(t))
    picture([(affinity.rotate(w,-t[0][1],origin=(0,0)),(201,162,74,255)),(at(-A),(150,160,170,200))],'/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/law.png')
    for th,a in t[::8]: print(round(th,2),round(a,2),end=' | ')
