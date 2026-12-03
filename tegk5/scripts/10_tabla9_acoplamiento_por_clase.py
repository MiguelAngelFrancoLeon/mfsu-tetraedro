"""Tabla 9 y comparacion a igual clase y satisfaccion (clase 2): efecto del acoplamiento por origen sobre Omega."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.cluster import cluster_obs
from tegk5.coup import make_Jc, simulate_c
p = 0.5
print("== Tabla 9: Omega por clase de cluster (p-=0.5, T=0.15) ==")
print("modelo                  clase0            clase2            clase4")
for lab, Jc0, var in [("sin acoplar",0.0,'none'),("ferro Jc=0.25",0.25,'ferro'),("ferro Jc=0.5",0.5,'ferro'),("ferro Jc=1.0",1.0,'ferro'),("signos alea Jc=0.5",0.5,'same'),("signos alea Jc=1.0",1.0,'same')]:
    acc = {0: [], 2: [], 4: []}
    for t in range(scale(80)):
        g = np.random.default_rng(900 + t)
        J = make_J(p, g); Jc = make_Jc(p if var == 'same' else 0.0, g, Jc0) if Jc0 > 0 else np.zeros((N, N, N))
        r = simulate_c(J, Jc, g); _, _, out = cluster_obs(r, J)
        for k in range(N):
            rows = [o for o in out if o[0] == k]
            acc[rows[0][4]].append(np.mean([o[2] for o in rows]))
    f = lambda a: f"{np.mean(a):.3f}({np.std(a,ddof=1)/np.sqrt(len(a)):.3f}) n={len(a):<3}" if len(a) > 1 else "-"
    print(f"{lab:<22}  {f(acc[0])}  {f(acc[2])}  {f(acc[4])}")
print("\n== Clase 2 a igual satisfaccion de enlace (200 realizaciones por modelo) ==")
def collect(Jc0, var):
    pts = []
    for t in range(scale(200)):
        g = np.random.default_rng(2000 + t)
        J = make_J(p, g); Jc = make_Jc(p if var == 'same' else 0.0, g, Jc0) if Jc0 > 0 else np.zeros((N, N, N))
        r = simulate_c(J, Jc, g); _, _, out = cluster_obs(r, J)
        for k in range(N):
            rows = [o for o in out if o[0] == k]
            if rows[0][4] != 2: continue
            nodes = [x for x in range(N) if x != k]
            sat = np.mean([np.sign(J[k, a, b]) * np.dot(r[a, k], r[b, k]) for a, b in itertools.combinations(nodes, 2)])
            pts.append((sat, np.mean([o[2] for o in rows])))
    return np.array(pts)
base = collect(0.0, 'none'); fer = collect(1.0, 'ferro'); sg = collect(1.0, 'same')
print("sat_bin        sin acoplar         ferro Jc=1.0        signos alea Jc=1.0")
for lo in np.arange(0.1, 0.8, 0.1):
    def f(a):
        m = (a[:, 0] >= lo) & (a[:, 0] < lo + 0.1)
        return "        -        " if m.sum() < 25 else f"{a[m,1].mean():.3f}({a[m,1].std(ddof=1)/np.sqrt(m.sum()):.3f}) n={m.sum():<4}"
    print(f"[{lo:.1f},{lo+0.1:.1f})  {f(base)}  {f(fer)}  {f(sg)}")
print("\nsatisfaccion media: sin acoplar %.3f  ferro %.3f  signos %.3f" % (base[:, 0].mean(), fer[:, 0].mean(), sg[:, 0].mean()))
