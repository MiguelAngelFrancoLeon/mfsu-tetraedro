"""Seccion 11.8: verificacion angulo(H)=Omega, Omega por clase del K4 (T=0.05,0.15,0.5), prediccion por mezcla de clases y Omega por clase a igual satisfaccion de enlace."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.chi import min_rot, solid_angle, rot_angle
from tegk5.teg_k5 import normalize
from tegk5.k4 import sim_k4, obs_k4, Jclass, class_probs
rng0 = np.random.default_rng(0); err = []
for _ in range(scale(2000)):
    v = normalize(rng0.normal(size=(3, 3)))
    H = min_rot(v[2], v[0]) @ min_rot(v[1], v[2]) @ min_rot(v[0], v[1])
    a = rot_angle(H); om = solid_angle(*v)
    err.append(min(abs(a - om), abs(a - (2 * np.pi - om))))
print("max |angulo(H) - Omega| =", max(err))
rng = np.random.default_rng(11); res = {}; M = scale(1500, 50)
print("\nClase por T: Omega, chi, satisfaccion de enlace")
for T in [0.05, 0.15, 0.5]:
    for c in [0, 2, 4]:
        Jm = Jclass(c); r = sim_k4(Jm, M, T, rng); om, ch, eb = obs_k4(r, Jm)
        res[(T, c)] = (om.mean(), ch.mean())
        print(f"T={T} clase {c}: Omega={om.mean():.3f}({om.std(ddof=1)/np.sqrt(M):.3f}) chi={ch.mean():.3f} sat={eb.mean():+.3f}")
print("\nPrediccion por mezcla de clases a T=0.15 (comparar con 08_..., sin acoplar):")
for p in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
    p0, p2, p4 = class_probs(p)
    om = p0 * res[(0.15, 0)][0] + p2 * res[(0.15, 2)][0] + p4 * res[(0.15, 4)][0]
    ch = p0 * res[(0.15, 0)][1] + p2 * res[(0.15, 2)][1] + p4 * res[(0.15, 4)][1]
    print(f"p={p}: P(0,2,4)=({p0:.3f},{p2:.3f},{p4:.3f})  Omega pred={om:.3f}  chi pred={ch:.3f}")
print("\nOmega por clase a igual satisfaccion media (bins de 0.1, >=40 clusters por clase)")
rng = np.random.default_rng(5); rows = []; M2 = scale(600, 50)
for T in [0.05, 0.15, 0.3, 0.6, 1.0]:
    for c in [0, 2, 4]:
        Jm = Jclass(c); r = sim_k4(Jm, M2, T, rng); om, ch, eb = obs_k4(r, Jm)
        for a, b, d in zip(eb, om, ch): rows.append((c, T, a, b, d))
rows = np.array(rows)
print("sat_bin   clase0          clase2          clase4")
for lo in np.arange(-0.1, 1.0, 0.1):
    out = []
    for c in [0, 2, 4]:
        m = (rows[:, 0] == c) & (rows[:, 2] >= lo) & (rows[:, 2] < lo + 0.1)
        out.append((rows[m, 3].mean(), rows[m, 3].std(ddof=1) / np.sqrt(m.sum()), m.sum()) if m.sum() >= 5 else None)
    if sum(o is not None for o in out) >= 2:
        f = lambda o: "      -         " if o is None else f"{o[0]:.3f}({o[1]:.3f}) n={o[2]:<4}"
        print(f"[{lo:+.1f},{lo+0.1:+.1f})  {f(out[0])}  {f(out[1])}  {f(out[2])}")
