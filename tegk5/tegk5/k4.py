"""Cluster K4 aislado (4 espines de Heisenberg) con una arista negativa por clase de frustracion."""
import numpy as np, itertools
from .chi import solid_angle
nodes4 = [0, 1, 2, 3]

def sim_k4(Jmat, M, T, rng, steps=800, dt=0.004):
    r = rng.normal(size=(M, 4, 3)); r /= np.linalg.norm(r, axis=-1, keepdims=True)
    for _ in range(steps):
        F = np.einsum('ij,mjc->mic', Jmat, r)
        d = F * dt + np.sqrt(2 * T * dt) * rng.normal(size=r.shape)
        d -= np.sum(d * r, axis=-1, keepdims=True) * r
        r = r + d; r /= np.linalg.norm(r, axis=-1, keepdims=True)
    return r

def obs_k4(r, Jmat):
    M = r.shape[0]; om = np.zeros(M); ch = np.zeros(M); eb = np.zeros(M)
    sg = np.sign(Jmat)
    for m in range(M):
        o = []; c = []
        for tri in itertools.combinations(nodes4, 3):
            oo = []
            for ap in range(3):
                a = tri[ap]; x, y = [t for t in tri if t != a]
                oo.append(solid_angle(r[m, a], sg[a, x] * r[m, x], sg[a, y] * r[m, y]))
            o.append(np.mean(oo)); c.append(abs(np.dot(r[m, tri[0]], np.cross(r[m, tri[1]], r[m, tri[2]]))))
        om[m] = np.mean(o); ch[m] = np.mean(c)
        eb[m] = np.mean([sg[i, j] * np.dot(r[m, i], r[m, j]) for i, j in itertools.combinations(nodes4, 2)])
    return om, ch, eb

def Jclass(c, J0=0.5):
    """clase 0: todo +; clase 2: una arista negativa (2 triangulos frustrados); clase 4: todo -."""
    Jm = np.full((4, 4), J0); np.fill_diagonal(Jm, 0)
    if c == 2: Jm[0, 1] = Jm[1, 0] = -J0
    if c == 4: Jm = -Jm
    return Jm

def class_probs(p):
    P0 = (1 - p) ** 6 + 4 * p ** 3 * (1 - p) ** 3 + 3 * p ** 4 * (1 - p) ** 2
    P4 = p ** 6 + 4 * p ** 3 * (1 - p) ** 3 + 3 * p ** 2 * (1 - p) ** 4
    return P0, 1 - P0 - P4, P4
