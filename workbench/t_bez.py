import sys, random
from flat25 import *
from shapely.ops import unary_union
S="watch-bezel"
def plane(over):
    ns = parts(S, over); return ns
def main():
    import json
    bad=0; n=0
    for over in [{}, *samples(S, 30)]:
        ns = parts(S, over); 
        b, s, seat = (ns[k]() for k in ("bezel_ring","click_spring","case_seat"))
        m = ns["spring_high"]/2
        B = unary_union([p for p,a,c in b.l if a<m<c]); C = unary_union([p for p,a,c in s.l if a<m<c]); T=unary_union([p for p,a,c in seat.l if a<m<c])
        st = ns["STEP"]; msg=[]
        if C.intersection(T).area>1e-3: msg.append("spring in seat")
        if B.intersection(C).area>1e-3: msg.append("spring in bezel %.3f"%B.intersection(C).area)
        if len(getattr(C,"geoms",[C]))!=1: msg.append("spring in pieces")
        # turn each way: how far before it meets, how far the nose must give
        def give(sg):
            worst=0
            for i in range(1,21):
                X=affinity.rotate(B, sg*st*i/20, origin=(0,0)).intersection(C)
                if not X.is_empty and X.area>1e-4:
                    # depth: farthest reach of nose beyond the bezel's edge measured on radius
                    worst=max(worst, i)
            return worst
        def first(sg):
            for i in range(1,41):
                if affinity.rotate(B, sg*st*i/40, origin=(0,0)).intersection(C).area>1e-3: return i/40
            return None
        f=(first(1), first(-1))
        if None in f: msg.append(f"no click {f}")
        if ns["one_way"] and f[1] and f[1]>0.4: msg.append(f"turns back {f}")
        if ns["DEPTH"] > ns["BLADE_IN"]-ns["POST"]-ns["play"]+1e-6: msg.append("no room to give")
        n+=1
        if msg: bad+=1; print(over, msg)
    print(n, "tried", bad, "bad")
main()
