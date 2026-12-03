"""Frontera exacta de un 4-simplex: normales por tetraedro en marcos locales, deficit de Regge,
transporte por SVD de normales y conexion geometrica por pegado de vertices del triangulo compartido."""
import numpy as np, itertools
from scipy.stats import special_ortho_group
N = 5
tris = list(itertools.combinations(range(N), 3))
pairs = list(itertools.combinations(range(N), 2))

def regular_simplex():
    E = np.eye(5) - np.ones((5, 5)) / 5
    u, s, vt = np.linalg.svd(E)
    return E @ vt[:4].T            # 5 puntos en R^4, arista sqrt(2)

def _tet_frame(P, i):
    verts = [m for m in range(N) if m != i]; p0 = P[verts[0]]
    Q, _ = np.linalg.qr(np.stack([P[m] - p0 for m in verts[1:]], axis=1))   # 4x3
    w = np.linalg.svd(Q.T)[2][-1]
    cen = np.mean([P[m] for m in verts], axis=0)
    if w @ (cen - P[i]) < 0: w = -w
    if np.linalg.det(np.column_stack([w, Q])) < 0: Q[:, 0] *= -1         # orientacion de frontera
    return verts, p0, Q

def normals(P, scramble=True, rng=None):
    """n[i,k] = normal saliente de la cara (i,k) en el marco local del tetraedro i."""
    n = np.zeros((N, N, 3))
    for i in range(N):
        verts, p0, Q = _tet_frame(P, i)
        x = {m: Q.T @ (P[m] - p0) for m in verts}
        Ri = special_ortho_group.rvs(3, random_state=rng) if scramble else np.eye(3)
        for k in verts:
            f = [m for m in verts if m != k]
            v = np.cross(x[f[1]] - x[f[0]], x[f[2]] - x[f[0]]); v /= np.linalg.norm(v)
            if v @ (x[k] - x[f[0]]) > 0: v = -v
            n[i, k] = Ri @ v
    return n

def deficit(n):
    eps = {}
    for tri in tris:
        s = 0
        for t in tri:
            x, y = [a for a in tri if a != t]
            s += np.pi - np.arccos(np.clip(n[t, x] @ n[t, y], -1, 1))
        eps[tri] = 2 * np.pi - s
    return eps

def _kabsch(A, B):
    L, S, Vt = np.linalg.svd(B @ A.T); d = np.sign(np.linalg.det(L @ Vt))
    U = L @ np.diag([1, 1, d if d != 0 else 1]) @ Vt
    return U, np.linalg.norm(U @ A - B)

def holo(n, sgn=+1):
    """Holonomia por SVD de normales (B con signo sgn). Devuelve ({triangulo: angulo}, residuo medio)."""
    U = {}; res = []
    for i, j in pairs:
        C = [k for k in range(N) if k not in (i, j)]
        A = np.stack([n[i, c] for c in C], 1); B = sgn * np.stack([n[j, c] for c in C], 1)
        u, r = _kabsch(A, B); U[(i, j)] = u; U[(j, i)] = u.T; res.append(r)
    al = {}
    for i, j, k in tris:
        H = U[(k, i)] @ U[(j, k)] @ U[(i, j)]
        al[(i, j, k)] = np.arccos(np.clip((np.trace(H) - 1) / 2, -1, 1))
    return al, np.mean(res)

def local_coords(P, scr_rng):
    """X[i][m] = coordenadas 3D del vertice m en el marco local del tetraedro i (rotacion + traslacion aleatorias)."""
    X = {}
    for i in range(N):
        verts, p0, Q = _tet_frame(P, i)
        Ri = special_ortho_group.rvs(3, random_state=scr_rng); ti = scr_rng.normal(size=3)
        X[i] = {m: Ri @ (Q.T @ (P[m] - p0)) + ti for m in verts}
    return X

def rigid(Xa, Xb, verts):
    """Movimiento rigido propio (R,t) con R Xb[v] + t = Xa[v] para v en verts (3 puntos)."""
    a = np.array([Xa[v] for v in verts]); b = np.array([Xb[v] for v in verts])
    ca, cb = a.mean(0), b.mean(0)
    L, S, Vt = np.linalg.svd((a - ca).T @ (b - cb)); d = np.sign(np.linalg.det(L @ Vt))
    R = L @ np.diag([1, 1, d]) @ Vt
    return R, ca - R @ cb, np.linalg.norm((R @ (b - cb).T).T + ca - a)

def holo_geo(X):
    """Holonomia de la conexion geometrica: H = g_ik g_kj g_ji (g[(a,b)] lleva coordenadas de b a coordenadas de a)."""
    g = {}; maxres = 0
    for i, j in pairs:
        tri = [m for m in range(N) if m not in (i, j)]
        R, t, res = rigid(X[i], X[j], tri); maxres = max(maxres, res)
        g[(i, j)] = (R, t); Rt = R.T; g[(j, i)] = (Rt, -Rt @ t)
    def M(a, b):
        R, t = g[(a, b)]; m = np.eye(4); m[:3, :3] = R; m[:3, 3] = t; return m
    out = {}
    for i, j, k in tris:
        H = M(i, k) @ M(k, j) @ M(j, i)
        out[(i, j, k)] = np.arccos(np.clip((np.trace(H[:3, :3]) - 1) / 2, -1, 1))
    return out, maxres
