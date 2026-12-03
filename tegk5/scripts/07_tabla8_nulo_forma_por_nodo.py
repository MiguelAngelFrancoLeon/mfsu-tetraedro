"""Tabla 8: nulo de forma por nodo (conjuntos {r_{i->c}} barajados entre realizaciones) + invariancia de alpha_inv bajo rotaciones independientes por nodo (11.7)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.inv import holonomy_inv
from tegk5.coup import make_Jc, simulate_c
from scipy.stats import special_ortho_group
P = scale(40)
def gen(p, Jc0, T, seed0):
    rs=[]; Js=[]
    for t in range(P):
        g = np.random.default_rng(seed0 + t)
        J = make_J(p, g); Jc = make_Jc(0.0, g, Jc0) if Jc0 > 0 else np.zeros((N, N, N))
        rs.append(simulate_c(J, Jc, g, T=T)); Js.append(J)
    return np.array(rs), np.array(Js)
rng = np.random.default_rng(99)
print("a_real | a_aleat (vectores iid) | a_barajado (conjuntos por origen barajados)")
for p, Jc0, T in [(1.0,0.0,0.15),(1.0,0.25,0.15),(1.0,0.5,0.15),(1.0,0.5,0.6),(1.0,1.0,0.05),(0.9,0.5,0.15)]:
    rs, Js = gen(p, Jc0, T, 9000)
    real = np.array([holonomy_inv(rs[t], Js[t]) for t in range(P)])
    ale=[]; bar=[]
    for _ in range(scale(400)):
        u = rng.integers(P)
        ale.append(holonomy_inv(normalize(rng.normal(size=(N, N, 3))), Js[u]))
        idx = rng.integers(0, P, size=N)
        bar.append(holonomy_inv(np.stack([rs[idx[i], i] for i in range(N)], 0), Js[u]))
    se = lambda x: np.std(x, ddof=1) / np.sqrt(len(x))
    print(f"p={p} Jc={Jc0} T={T}: real={real.mean():.3f}({se(real):.3f})  aleat={np.mean(ale):.3f}({se(ale):.3f})  barajado={np.mean(bar):.3f}({se(bar):.3f})")
print("\n== invariancia bajo rotaciones independientes por nodo origen (diferencia maxima) ==")
g = np.random.default_rng(4242); mx = 0
for t in range(scale(24)):
    J = make_J(1.0, g); r = simulate_c(J, make_Jc(0.0, g, 0.5), g)
    r2 = r.copy()
    for i in range(N): r2[i] = r[i] @ special_ortho_group.rvs(3, random_state=g).T
    mx = max(mx, abs(holonomy_inv(r, J) - holonomy_inv(r2, J)))
print("max |alpha_inv - alpha_inv(rotado)| =", mx)
