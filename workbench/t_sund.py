"""The shadow of the style, cast by the real sun, must lie along the hour line."""
from law import family
import math, random
random.seed(5); worst = 0; n = 0
def unit(v): d=math.sqrt(sum(x*x for x in v)); return [x/d for x in v]
for trial in range(60):
    o = {} if trial == 0 else dict(latitude=random.randrange(16,141)/2, southern=random.randrange(2), east=random.randrange(-40,41)/2, halves=1)
    f = family("sundial", o); lat = math.radians(f["latitude"]) * (-1 if f["southern"] else 1)
    for wall in (0, 1):
        slope, root, noon = (f["WALL"], f["WALL_ROOT"], -1) if wall else (f["FLAT"], f["FLAT_ROOT"], 1)
        for hour, start, way in f["lines"](slope, root, noon):
            H = math.radians(15 * (hour - 12) + f["east"])
            for dec in (-23.4, -10, 0, 10, 23.4):
                d = math.radians(dec)
                # toward the sun, in east, north, up
                E, N, U = -math.cos(d)*math.sin(H), math.sin(d)*math.cos(lat)-math.cos(d)*math.sin(lat)*math.cos(H), math.sin(d)*math.sin(lat)+math.cos(d)*math.cos(lat)*math.cos(H)
                if U < 0.05: continue
                s = -1 if f["southern"] else 1
                if wall: sun = (E*s, U, -N*s)                 # viewer looks at the wall: x to the right, y up, z out of the wall
                else: sun = (E*s, N*s, U)                      # +y toward the pole
                if sun[2] < 0.05: continue
                L = f["STYLE"]; edge = math.copysign(f["HALF"], start[0])
                tip = (edge, root + noon*L*math.cos(slope), L*math.sin(slope)); k = tip[2]/sun[2]
                p = (tip[0]-sun[0]*k, tip[1]-sun[1]*k); v = (p[0]-start[0], p[1]-start[1]); m = math.hypot(*v)
                off = abs(v[0]*way[1]-v[1]*way[0])/m; along = v[0]*way[0]+v[1]*way[1]
                assert along > 0, (o, wall, hour, dec)
                worst = max(worst, math.degrees(math.asin(min(1,off)))); n += 1
print("shadows", n, "worst angle off the line", worst)
