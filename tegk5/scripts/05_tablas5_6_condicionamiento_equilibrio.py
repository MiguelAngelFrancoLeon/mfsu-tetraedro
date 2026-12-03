"""Tablas 5 y 6: condicionamiento con acoplamiento (p=0) y equilibrio 800 vs 8000 pasos."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.inv import holonomy_inv
from tegk5.coup import make_Jc, simulate_c
print("== Tabla 5: condicionamiento de A y residuo, p=0 ==")
for lab, Jc0 in [("sin acoplamiento", 0.0), ("acoplado ferro", 0.5)]:
    cs=[];rs=[];al=[]
    for t in range(scale(30)):
        g = np.random.default_rng(100 + t); J = make_J(0.0, g); Jc = make_Jc(0.0, g, Jc0)
        r = simulate_c(J, Jc, g); a, res, c = holonomy(r, True); al.append(a); rs.append(res); cs.append(c)
    print(f"{lab}: alpha={np.mean(al):.3f} resid={np.mean(rs):.3f} cond mediana={np.median(cs):.1f}")
print("== Tabla 6: equilibrio (800 vs 8000 pasos) ==")
for p in [0.0, 0.4, 1.0]:
    for steps in [800, 8000]:
        Qs=[];As=[];Ai=[]
        for t in range(scale(20)):
            g = np.random.default_rng(300 + t); J = make_J(p, g)
            r = simulate_c(J, np.zeros((N, N, N)), g, steps=steps)
            Qs.append(Q(r)); As.append(holonomy(r)); Ai.append(holonomy_inv(r, J))
        print(f"p={p} pasos={steps}: Q={np.mean(Qs):.3f} a_naive={np.mean(As):.3f} a_inv={np.mean(Ai):.3f}")
