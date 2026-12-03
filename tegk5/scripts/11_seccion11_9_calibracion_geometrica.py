"""Seccion 11.9 y Tabla 10: calibracion sobre la frontera exacta de un 4-simplex (conexion geometrica vs SVD de normales vs deficit de Regge)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from scipy.stats import pearsonr, spearmanr
from tegk5.geo import *
rng = np.random.default_rng(3)
P = regular_simplex(); n0 = normals(P, scramble=False)
print("== 4-simplex regular ==")
eps = deficit(n0); print("deficit de Regge:", round(list(eps.values())[0], 4), "(esperado", round(2*np.pi-3*np.arccos(1/3), 4), ")")
print("cierre por tetraedro:", np.round(np.linalg.norm(n0.sum(1), axis=1), 6))
for sgn in [+1, -1]:
    a, res = holo(n0, sgn); print(f"signo {sgn:+d}: alpha medio={np.mean(list(a.values())):.4f} residuo medio={res:.4f}")
a1, _ = holo(n0, -1); a2, _ = holo(normals(P, True, rng), -1)
print("invariancia bajo marcos locales (signo -1): max diff =", max(abs(a1[t] - a2[t]) for t in tris))
print("\n== 4-simplex aleatorios: Pearson(alpha, deficit) con SVD de normales ==")
rows = {+1: [], -1: []}
for _ in range(scale(3000)):
    Pp = rng.normal(size=(5, 4)); n = normals(Pp, True, rng); e = deficit(n)
    for sgn in (+1, -1):
        a, _ = holo(n, sgn)
        for t in tris: rows[sgn].append((a[t], e[t]))
for sgn in (+1, -1):
    r = np.array(rows[sgn])
    print(f"signo {sgn:+d}: Pearson={pearsonr(r[:,0],r[:,1])[0]:+.3f} Spearman={spearmanr(r[:,0],r[:,1])[0]:+.3f} alpha medio={r[:,0].mean():.3f}")
print("\n== Tabla 10: perturbacion gaussiana (sigma) del simplex regular ==")
rng = np.random.default_rng(8); P0 = regular_simplex()
print("sigma  dif.abs.media(+1)  Pearson(+1)  Pearson(-1)")
for s in [0.0, 0.005, 0.02, 0.05, 0.1, 0.2, 0.4]:   # la fila s=0 consume numeros aleatorios y se conserva para reproducir la Tabla 10
    d=[]; pm=[]; pp=[]
    for _ in range(scale(1500)):
        Pp = P0 + s * rng.normal(size=(5, 4)); n = normals(Pp, True, rng); e = deficit(n)
        ap, _ = holo(n, +1); am, _ = holo(n, -1)
        for t in tris: d.append(abs(ap[t] - e[t])); pp.append((ap[t], e[t])); pm.append((am[t], e[t]))
    pp = np.array(pp); pm = np.array(pm)
    if s == 0.0: continue
    print(f"{s:<6} {np.mean(d):.4f}            {pearsonr(pp[:,0],pp[:,1])[0]:+.3f}       {pearsonr(pm[:,0],pm[:,1])[0]:+.3f}")
print("\n== Conexion geometrica (pegado por vertices del triangulo compartido) ==")
rng = np.random.default_rng(21)
X = local_coords(regular_simplex(), rng); a, res = holo_geo(X)
print("regular: angulo=%.4f deficit=%.4f residuo de pegado=%.1e" % (a[tris[0]], list(deficit(normals(regular_simplex(), False)).values())[0], res))
mr = 0; err = 0
for _ in range(scale(2000)):
    Pp = rng.normal(size=(5, 4)); X = local_coords(Pp, rng); a, res = holo_geo(X); mr = max(mr, res)
    e = deficit(normals(Pp, False))
    for t in tris:
        em = np.mod(e[t], 2 * np.pi); err = max(err, abs(a[t] - min(em, 2 * np.pi - em)))
print("simplejos aleatorios: max residuo de pegado=%.1e;  max |angulo_geo - plegado(deficit mod 2pi)| = %.1e" % (mr, err))
print("\n== Distancia angular Kabsch vs rotacion geometrica (mismos marcos) ==")
rng = np.random.default_rng(77)
def compare(Pp, label):
    scr = np.random.default_rng(1234); X = local_coords(Pp, scr)
    n = np.zeros((N, N, 3))
    for i in range(N):
        verts = [m for m in range(N) if m != i]
        for k in verts:
            f = [m for m in verts if m != k]
            v = np.cross(X[i][f[1]] - X[i][f[0]], X[i][f[2]] - X[i][f[0]]); v /= np.linalg.norm(v)
            if v @ (X[i][k] - X[i][f[0]]) > 0: v = -v
            n[i, k] = v
    out = {+1: [], -1: []}
    for i, j in pairs:
        tri = [m for m in range(N) if m not in (i, j)]
        Rg, _, _ = rigid(X[j], X[i], tri)
        A = np.stack([n[i, c] for c in tri], 1)
        for sgn in (+1, -1):
            B = sgn * np.stack([n[j, c] for c in tri], 1)
            U, _ = __import__('tegk5.geo', fromlist=['_kabsch'])._kabsch(A, B)
            out[sgn].append(np.arccos(np.clip((np.trace(U @ Rg.T) - 1) / 2, -1, 1)))
    print(f"{label}: Kabsch(+1) vs geometrica={np.mean(out[+1]):.3f} rad; Kabsch(-1)={np.mean(out[-1]):.3f} rad")
compare(regular_simplex(), "regular       ")
for s in [0.05, 0.2]: compare(regular_simplex() + s * rng.normal(size=(5, 4)), f"perturbado {s:<4}")
compare(rng.normal(size=(5, 4)), "aleatorio     ")
