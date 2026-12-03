"""Tabla 2 (alpha vs T en p=0), Tabla 3 (cambio de gauge) y seccion 8.4 (nulo de desacoplamiento). rng=default_rng(5)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
def energy(r, J): return -0.5 * np.einsum('kij,ikc,jkc->', J, r, r)
rng = np.random.default_rng(5)
print("== Tabla 3: r[i,k]->s r[i,k], J[k,i,j]->s_i s_j J ==")
for p in [0.0, 0.3, 0.5]:
    a0=[];a1=[];dE=[]
    for t in range(scale(30)):
        J = make_J(p, rng); r = simulate(J, rng)
        s = rng.choice([-1, 1], size=(N, N))
        r2 = r * s[:, :, None]; J2 = J * np.einsum('ki,kj->kij', s.T, s.T)
        dE.append(abs(energy(r, J) - energy(r2, J2)))
        a0.append(holonomy(r)); a1.append(holonomy(r2))
    print(f"p={p}: |dE|max={max(dE):.1e}  alpha antes={np.mean(a0):.3f}  tras gauge={np.mean(a1):.3f}  |diff| medio={np.mean(np.abs(np.array(a0)-np.array(a1))):.3f}")
print("== Tabla 2: alpha vs T en p=0 ==")
for T in [0.0, 0.02, 0.05, 0.15, 0.5]:
    a = []
    for t in range(scale(30)):
        J = make_J(0.0, rng); r = simulate(J, rng, T=T); a.append(holonomy(r))
    print(f"T={T}: alpha={np.mean(a):.3f}")
print("== 8.4: nulo por barajado de destinos entre realizaciones ==")
for p in [0.0, 0.4]:
    reals = []
    for t in range(scale(40)):
        J = make_J(p, rng); reals.append(simulate(J, rng))
    reals = np.array(reals)
    a_true = np.mean([holonomy(x) for x in reals])
    a_shuf = []
    for t in range(scale(300)):
        idx = rng.integers(0, len(reals), size=N)
        r = np.stack([reals[idx[k], :, k] for k in range(N)], axis=1)
        a_shuf.append(holonomy(r))
    print(f"p={p}: alpha real={a_true:.3f}  alpha barajado={np.mean(a_shuf):.3f}")
