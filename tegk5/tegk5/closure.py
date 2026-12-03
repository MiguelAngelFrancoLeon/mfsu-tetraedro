"""Deficit tipo Regge calculado solo con productos escalares dentro de cada nodo, y alpha por triangulo."""
import numpy as np
from .teg_k5 import N, pairs, tris

def eps_hat(r):
    out = {}
    for tri in tris:
        s = 0
        for t in tri:
            x, y = [a for a in tri if a != t]
            s += np.arccos(np.clip(r[t, x] @ r[t, y], -1, 1))
        out[tri] = s - np.pi
    return out

def alpha_tri(r):
    U = {}
    for i, j in pairs:
        C = [k for k in range(N) if k not in (i, j)]
        A = np.stack([r[i, k] for k in C], 1); B = np.stack([r[j, k] for k in C], 1)
        L, S, Vt = np.linalg.svd(B @ A.T); d = np.sign(np.linalg.det(L @ Vt))
        u = L @ np.diag([1, 1, d if d != 0 else 1]) @ Vt
        U[(i, j)] = u; U[(j, i)] = u.T
    return {t: np.arccos(np.clip((np.trace(U[(t[2], t[0])] @ U[(t[1], t[2])] @ U[(t[0], t[1])]) - 1) / 2, -1, 1)) for t in tris}
