"""Seccion 11.8: Omega y chi medios (holonomia geodesica por cluster) frente a nulos iid y barajado por nodo; sin acoplar y ferro por origen (Jc=0.5)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.cluster import cluster_obs
from tegk5.coup import make_Jc, simulate_c
P = scale(40); rng = np.random.default_rng(31)
se = lambda x: np.std(x, ddof=1) / np.sqrt(len(x))
for lab, Jc0 in [("SIN acoplamiento", 0.0), ("ferro por origen Jc=0.5", 0.5)]:
    print(f"\n=== {lab} (T=0.15, {P} realizaciones) ===")
    print("p    Omega_real     Omega_iid      Omega_barajado | chi_real      chi_iid       chi_barajado")
    for p in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        rs=[]; Js=[]
        for t in range(P):
            g = np.random.default_rng(5000 + t + int(p * 100) * 7)
            J = make_J(p, g); Jc = make_Jc(0.0, g, Jc0) if Jc0 > 0 else np.zeros((N, N, N))
            rs.append(simulate_c(J, Jc, g)); Js.append(J)
        rs = np.array(rs)
        real = np.array([cluster_obs(rs[t], Js[t])[:2] for t in range(P)])
        iid=[]; bar=[]
        for _ in range(scale(150)):
            u = rng.integers(P)
            iid.append(cluster_obs(normalize(rng.normal(size=(N, N, 3))), Js[u])[:2])
            idx = rng.integers(0, P, size=N)
            bar.append(cluster_obs(np.stack([rs[idx[i], i] for i in range(N)], 0), Js[u])[:2])
        iid = np.array(iid); bar = np.array(bar)
        f = lambda a, j: f"{a[:,j].mean():.3f}({se(a[:,j]):.3f})"
        print(f"{p:.1f}  {f(real,0):>13}  {f(iid,0):>13}  {f(bar,0):>13} | {f(real,1):>13}  {f(iid,1):>13}  {f(bar,1):>13}")
