"""Tabla 4: Delta = alpha_inv - nulo(vectores iid, mismos J) para tres modelos: sin acoplar, ferro por origen, signos aleatorios por origen (Jc=0.5)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.inv import holonomy_inv
from tegk5.coup import make_Jc, simulate_c
R = scale(24)
ps = np.round(np.arange(0, 1.01, 0.1), 1)
def run(label, Jc0, signs):
    print(f"\n--- {label} ---")
    print("p    Q     a_naive  a_inv   a_inv_nulo  dif    e.e.(dif)")
    for pi, p in enumerate(ps):
        rows = []
        for r_ in range(R):
            g = np.random.default_rng(20261202 + 100 * pi + r_)
            J = make_J(p, g)
            Jc = make_Jc(p if signs == 'same' else 0.0, g, Jc0) if Jc0 > 0 else np.zeros((N, N, N))
            r = simulate_c(J, Jc, g)
            ai = holonomy_inv(r, J)
            nul = np.mean([holonomy_inv(normalize(g.normal(size=(N, N, 3))), J) for _ in range(6)])
            rows.append((Q(r), holonomy(r), ai, nul))
        rows = np.array(rows); dif = rows[:, 2] - rows[:, 3]
        print(f"{p:.1f} {rows[:,0].mean():.3f}  {rows[:,1].mean():.3f}   {rows[:,2].mean():.3f}   {rows[:,3].mean():.3f}     {dif.mean():+.3f}  {dif.std(ddof=1)/np.sqrt(R):.3f}")
run("sin acoplamiento", 0.0, 'none')
run("ferro por origen (Jc=0.5, pc=0)", 0.5, 'ferro')
run("signos como intra (Jc=0.5, pc=p)", 0.5, 'same')
