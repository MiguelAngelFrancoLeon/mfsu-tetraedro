"""Transporte invariante bajo el gauge r_{i->k} -> s_ik r_{i->k}, J_ij^(k) -> s_ik s_jk J_ij^(k):
las columnas de B se sustituyen por sign(J_ij^(c)) * r_{j->c}."""
import numpy as np
from .teg_k5 import N, pairs, tris, kabsch

def holonomy_inv(r, J):
    U = {}
    for i, j in pairs:
        C = [k for k in range(N) if k not in (i, j)]
        A = np.stack([r[i, k] for k in C], axis=1)
        B = np.stack([np.sign(J[k, i, j]) * r[j, k] for k in C], axis=1)
        u, _, _ = kabsch(A, B); U[(i, j)] = u; U[(j, i)] = u.T
    al = [np.arccos(np.clip((np.trace(U[(k, i)] @ U[(j, k)] @ U[(i, j)]) - 1) / 2, -1, 1)) for i, j, k in tris]
    return np.mean(al)
