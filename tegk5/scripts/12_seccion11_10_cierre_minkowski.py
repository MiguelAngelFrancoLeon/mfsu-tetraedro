"""Seccion 11.10 y Tabla 11: cierre de Minkowski (AF por origen) con kappa, y nulo barajado por nodo para epsilon_hat y alpha."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
from tegk5.coup import make_Jc, simulate_c
from tegk5.closure import eps_hat, alpha_tri
R = scale(40); T = 0.15; rng = np.random.default_rng(9); rng0 = np.random.default_rng(10)   # rng0: solo para la fila kappa=0
def closure(r): return np.mean([np.linalg.norm(sum(r[i, k] for k in range(N) if k != i)) for i in range(N)])
def dev_regular(r): return np.mean([abs(r[i, x] @ r[i, y] + 1/3) for i in range(N) for x, y in itertools.combinations([k for k in range(N) if k != i], 2)])
v = normalize(np.random.default_rng(1).normal(size=(scale(400), N, N, 3)))
print("nulo iid: eps_hat=%.3f alpha=%.3f" % (np.mean([np.mean(list(eps_hat(x).values())) for x in v]), np.mean([np.mean(list(alpha_tri(x).values())) for x in v])))
print("kappa destino  cierre(k!=i)  |n.n'+1/3|  alpha real  alpha barajado    eps_hat real  eps_hat barajado")
for kap in [0.5, 1.5, 4.0, 0.0]:   # kappa=0 al final para no alterar el flujo aleatorio de los demas
    for lab, intra in [("J=0", False), ("ferro", True)]:
        rs = []
        for t in range(R):
            g = np.random.default_rng(6000 + t)
            J = make_J(0.0, g) if intra else np.zeros((N, N, N))
            Jc = make_Jc(1.0, g, kap) if kap > 0 else np.zeros((N, N, N))   # pc=1: todo AF
            rs.append(simulate_c(J, Jc, g, T=T))
        rs = np.array(rs)
        cl = np.mean([closure(x) for x in rs]); dv = np.mean([dev_regular(x) for x in rs])
        al = np.mean([np.mean(list(alpha_tri(x).values())) for x in rs]); eh = np.mean([np.mean(list(eps_hat(x).values())) for x in rs])
        ab=[]; eb=[]
        for _ in range(scale(300)):
            idx = (rng0 if kap == 0 else rng).integers(0, R, size=N); x = np.stack([rs[idx[i], i] for i in range(N)], 0)
            ab.append(np.mean(list(alpha_tri(x).values()))); eb.append(np.mean(list(eps_hat(x).values())))
        print(f"{kap:<5} {lab:<7} {cl:.3f}         {dv:.3f}       {al:.3f}       {np.mean(ab):.3f}({np.std(ab)/np.sqrt(len(ab)):.3f})       {eh:.3f}        {np.mean(eb):.3f}")
