"""Acoplamiento por origen: E_c = - sum_i sum_{k<l} Jc[i,k,l] r_{i->k}.r_{i->l}."""
import numpy as np, itertools
from .teg_k5 import N, normalize

def make_Jc(pc, rng, Jc0):
    Jc = np.zeros((N, N, N))
    for i in range(N):
        for k, l in itertools.combinations([x for x in range(N) if x != i], 2):
            s = -1 if rng.random() < pc else 1
            Jc[i, k, l] = Jc[i, l, k] = s * Jc0
    return Jc

def simulate_c(J, Jc, rng, T=0.15, dt=0.004, steps=800, Gamma=1.0):
    r = normalize(rng.normal(size=(N, N, 3)))
    for _ in range(steps):
        F = np.einsum('kij,jkc->ikc', J, r) + np.einsum('ikl,ilc->ikc', Jc, r)
        d = Gamma * F * dt + np.sqrt(2 * Gamma * T * dt) * rng.normal(size=r.shape)
        d -= np.sum(d * r, axis=-1, keepdims=True) * r
        r = normalize(r + d)
    return r
