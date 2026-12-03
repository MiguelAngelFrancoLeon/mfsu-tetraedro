"""Tabla 1: barrido original (modelo sin acoplar, transporte ingenuo), con residuo y cond(A). Semilla 20261202+100*p_index+r."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
R = scale(24)
print("p   Q       alpha   e.e.  residuo  cond(A)")
for pi, p in enumerate(np.round(np.arange(0, 1.01, 0.1), 1)):
    Qs=[];As=[];Rs=[];Cs=[]
    for r_ in range(R):
        rng = np.random.default_rng(20261202 + 100 * pi + r_)
        J = make_J(p, rng); r = simulate(J, rng)
        a, rs, cn = holonomy(r, True)
        Qs.append(Q(r)); As.append(a); Rs.append(rs); Cs.append(cn)
    print(f"{p:.1f} {np.mean(Qs):.3f}  {np.mean(As):.3f}  {np.std(As,ddof=1)/np.sqrt(R):.3f} {np.mean(Rs):.3f}  {np.median(Cs):.1f}")
