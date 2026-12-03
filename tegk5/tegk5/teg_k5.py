"""Modelo K5: vectores relacionales r[i,k] en S^2 (i = origen, k = destino), dinamica de Langevin
sobreamortiguada proyectada, transporte por SVD (Kabsch) y holonomia efectiva.
OJO: la diagonal r[i,i] existe en el array pero no interviene en la dinamica ni en los observables."""
import numpy as np, itertools
N = 5
pairs = list(itertools.combinations(range(N), 2))
tris = list(itertools.combinations(range(N), 3))

def normalize(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)

def make_J(p, rng, J0=0.5):
    """J[k,i,j] simetrico en (i,j), i,j != k; signo negativo con probabilidad p."""
    J = np.zeros((N, N, N))
    for k in range(N):
        for i, j in itertools.combinations([x for x in range(N) if x != k], 2):
            s = -1 if rng.random() < p else 1
            J[k, i, j] = J[k, j, i] = s * J0
    return J

def simulate(J, rng, T=0.15, dt=0.004, steps=800, Gamma=1.0, r0=None):
    r = normalize(rng.normal(size=(N, N, 3))) if r0 is None else r0.copy()
    for _ in range(steps):
        F = np.einsum('kij,jkc->ikc', J, r)
        noise = rng.normal(size=r.shape)
        drift = Gamma * F * dt + np.sqrt(2 * Gamma * T * dt) * noise
        drift -= np.sum(drift * r, axis=-1, keepdims=True) * r
        r = normalize(r + drift)
    return r

def kabsch(A, B):
    """Rotacion propia U que minimiza ||U A - B||_F. Devuelve (U, residuo, cond(A))."""
    M = B @ A.T
    L, S, Vt = np.linalg.svd(M)
    d = np.sign(np.linalg.det(L @ Vt))
    U = L @ np.diag([1, 1, d if d != 0 else 1]) @ Vt
    return U, np.linalg.norm(U @ A - B), np.linalg.cond(A)

def holonomy(r, return_diag=False):
    """alpha ingenuo: media sobre los 10 triangulos del angulo de U_ki U_jk U_ij."""
    U = {}; res = []; cond = []
    for i, j in pairs:
        C = [k for k in range(N) if k not in (i, j)]
        A = np.stack([r[i, k] for k in C], axis=1)
        B = np.stack([r[j, k] for k in C], axis=1)
        u, rs, cn = kabsch(A, B)
        U[(i, j)] = u; U[(j, i)] = u.T; res.append(rs); cond.append(cn)
    al = []
    for i, j, k in tris:
        H = U[(k, i)] @ U[(j, k)] @ U[(i, j)]
        al.append(np.arccos(np.clip((np.trace(H) - 1) / 2, -1, 1)))
    a = np.mean(al)
    return (a, np.mean(res), np.median(cond)) if return_diag else a

def Q(r):
    s = 0
    for k in range(N):
        s += np.linalg.norm(sum(r[i, k] for i in range(N) if i != k) / 4)
    return s / N
