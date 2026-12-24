from law import *
from collections import Counter
import sys, random
CW=Path('../clones/commons-wt').resolve()
S_='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
rot=lambda g,a,o=(0,0): affinity.rotate(g,a,origin=o)
def load(slug,over):
    m=json.loads((CW/slug/'project.json').read_text()); ns={p['id']:p['default'] for p in m['parameters']}; ns.update({k:v for k,v in over.items() if k in ns or k=='recoil'}); ns.update(cq=Stub(),math=math,target_part='recoil_anchor')
    g=dict(ns); exec(compile((CW/slug/'main.py').read_text().replace('import cadquery as cq',''),slug,'exec'),g); return g
def nib(g,side):
    r_let=g['r_near'] if side<0 else g['r_far']; a_let=g['tip_direction'](r_let)+g['start']-g['impulse']; face=g['recoil_face'](side)
    r_e,a_e=face[-1]; last=min(face[0][1],a_let)+g['nib_length']
    o=[g['at'](r,a,side) for r,a in face]+[g['at'](r_e,a_e+(last-a_e)*i/4,side) for i in range(1,5)]+[g['at'](r_let,last+(a_let-last)*i/12,side) for i in range(13)]
    return affinity.translate(poly(o),0,g['D'])
def tooth(g):
    r=g['r_tip']; q=g['r_rim']-1; w=g['tip_width']
    return poly([(r,0),(r-w*w/(2*r),w),(q,g['heel']+g['tooth_base']),(q,g['heel'])])
def test(v={},draw=False,A=3.0,n=60):
    w=load('escape-wheel',v); a=load('escapement-pallets',v); N=w['teeth']; p=360/N
    W=unary_union([rot(tooth(w),k*p) for k in range(N)]+[Point(0,0).buffer(w['r_rim'],128)]); B=unary_union([nib(a,-1),nib(a,1)]); c=(0,a['D'])
    t=cycle(W,lambda q:rot(B,q,c),[A*math.cos(math.pi*i/n) for i in range(2*n)],step=.1)
    if t is None: return ['jam']
    turn=t[-1][1]-t[0][1]; d=[y[1]-x[1] for x,y in zip(t,t[1:])]; back=-sum(x for x in d if x<0); bad=[]
    if abs(turn-p)>.06*p: bad.append('turn %.1f'%turn)
    big=[(round(x[0],2),round(z,2)) for x,z in zip(t,d) if z>.55*a['drop']]
    if draw:
        print('turn',round(turn,2),'of',p,'recoil in all',round(back,2),'drops',big)
        picture([(rot(W,-t[0][1]),(201,162,74,255)),(rot(B,t[0][0],c),(120,130,140,255))],S_+'v.png',900)
    if back<.3*a['recoil']: bad.append('no recoil')
    return bad
def draw_sets(n,seed):
    ms=[json.loads((CW/s/'project.json').read_text()) for s in ('escape-wheel','escapement-pallets')]; r=random.Random(seed); rules=[c['expression'].replace('&&',' and ').replace('||',' or ') for m in ms for c in m['constraints']]
    while n:
        v={}
        for m in ms:
            for p in m['parameters']:
                x=round(p['min']+p['step']*r.randint(0,round((p['max']-p['min'])/p['step'])),4); v.setdefault(p['id'],int(x) if isinstance(p['default'],int) else x)
        v.setdefault('recoil',round(r.uniform(.2,1),2))
        if all(eval(e,{},v) for e in rules): n-=1; yield v
if __name__=='__main__':
    print(test({},True)); c=Counter()
    for v in draw_sets(int(sys.argv[1]),2):
        x=test(v,n=40); c.update(['bad' if x else 'ok'])
        if x and c['bad']<9: print(x,*[f"{k}={v[k]}" for k in ('teeth','outer_dia','span','impulse','lock','drop','recoil','nib_length','tooth_height','undercut','tooth_base')])
    print(c)
