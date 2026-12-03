"""Omega y chi por triangulo dentro de cada cluster (destino k), con signos de J^(k)."""
import numpy as np, itertools
from .teg_k5 import N
from .chi import solid_angle

def cluster_obs(r, J):
    """Devuelve (Omega_medio, chi_medio, filas (k, tri, Omega_apex_medio, chi, n_triangulos_frustrados_del_cluster))."""
    out = []
    for k in range(N):
        nodes = [x for x in range(N) if x != k]
        sg = lambda a, b: np.sign(J[k, a, b])
        nf = sum(1 for (a, x, y) in itertools.combinations(nodes, 3) if sg(a, x) * sg(x, y) * sg(a, y) < 0)
        for tri in itertools.combinations(nodes, 3):
            oms = []
            for ap in range(3):
                a = tri[ap]; x, y = [t for t in tri if t != a]
                oms.append(solid_angle(r[a, k], sg(a, x) * r[x, k], sg(a, y) * r[y, k]))
            chi = abs(np.dot(r[tri[0], k], np.cross(r[tri[1], k], r[tri[2], k])))
            out.append((k, tri, np.mean(oms), chi, nf))
    return np.mean([o[2] for o in out]), np.mean([o[3] for o in out]), out
