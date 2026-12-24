S = "brake-generator"
PARTS = {n: (S, n) for n in ("glide_wheel", "upper_disc", "coil_bridge")}
f = run(S, "none"); N = 2 * f["pairs"]
for k in range(N): PARTS.update({f"low{k}": (S, "magnet"), f"up{k}": (S, "magnet")})
for k in range(f["pairs"]): PARTS[f"coil{k}"] = (S, "coil")
JOINED = [("glide_wheel", "upper_disc")]
STEPS, SHOW, VIEWS = 8, [0.0, 0.4], ["iso", "front"]
def pose(t):
    a = 360 * t / 2; out = {"coil_bridge": loc(), "glide_wheel": loc(rz=a), "upper_disc": loc(rz=a)}
    for k in range(N): out[f"low{k}"] = loc(rz=a + 360 * k / N); out[f"up{k}"] = loc(rz=a + 360 * k / N) * loc(rx=180)
    for k in range(f["pairs"]): out[f"coil{k}"] = loc(rz=360 * k / f["pairs"])
    return out
