"""The barrel: hooks through the ribbon's eyes, nothing else meeting, turns apart."""
from flat25 import *
from collections import Counter
S='mainspring-barrel'
def test(v={}):
    f=parts(S,v); at={k:f[k]() for k in ('barrel','cover','core')}; bad=[]
    for s in ('spring_wound','spring_down'):
        r=f[s]()
        for k in at:
            c=common(r,at[k])
            if c>1e-3: bad.append(f'{s} meets {k}')
        # the hook must stop the ribbon that is pulled: turn the ribbon a little the way it pulls
        d=math.degrees(.6/f['NEAR']); 
        if common(r.at(0,0,d),at['core'])<1e-3: bad.append(s+' slips off the core')
        d=math.degrees(.6/f['FAR'])
        if common(r.at(0,0,-d),at['barrel'])<1e-3: bad.append(s+' slips off the drum')
        for g,a,b in r.l:
            if len(getattr(g,'geoms',[g]))>4: bad.append(s+' pieces')
    if common(at['barrel'],at['core'])>1e-3: bad.append('core meets drum')
    if common(at['cover'],at['core'])>1e-3: bad.append('core meets cover')
    return bad
print(test()); c=Counter()
for v in samples(S,60,3): c.update(test(v) or ['ok'])
print(c)
