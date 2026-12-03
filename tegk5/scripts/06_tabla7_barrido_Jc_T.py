"""Tabla 7: barrido de Jc y T en p=0.8, 0.9, 1.0. Uso: python 06_...py ferro|same. Semilla 777+1000*int(10p)+r. Tarda varios minutos."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.inv import holonomy_inv
from tegk5.coup import make_Jc, simulate_c
R = scale(24)
variant = sys.argv[1] if len(sys.argv) > 1 else 'ferro'
Jcs = [0.0, 0.1, 0.25, 0.5, 1.0]; Ts = [0.05, 0.15, 0.3, 0.6]
print(f"variante={variant}  Delta=a_inv-nulo (rad), e.e. entre parentesis; c=mediana cond(A)")
for p in [0.8, 0.9, 1.0]:
    print(f"\np-={p}")
    print("Jc\\T   " + "".join(f"{T:>20}" for T in Ts))
    for Jc0 in Jcs:
        row = []
        for T in Ts:
            d=[]; cs=[]
            for r_ in range(R):
                g = np.random.default_rng(777 + 1000 * int(p * 10) + r_)
                J = make_J(p, g)
                Jc = make_Jc(p if variant == 'same' else 0.0, g, Jc0) if Jc0 > 0 else np.zeros((N, N, N))
                r = simulate_c(J, Jc, g, T=T)
                a = holonomy_inv(r, J)
                nul = np.mean([holonomy_inv(normalize(g.normal(size=(N, N, 3))), J) for _ in range(6)])
                d.append(a - nul); cs.append(holonomy(r, True)[2])
            d = np.array(d)
            row.append(f"{d.mean():+.3f}({d.std(ddof=1)/np.sqrt(R):.3f}) c{np.median(cs):.0f}")
        print(f"{Jc0:<6} " + "".join(f"{x:>20}" for x in row))
