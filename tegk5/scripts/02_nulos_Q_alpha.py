"""Seccion 8.1-8.2: nulos de Q (4 vectores iid) y de alpha ingenuo (20 vectores iid)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, itertools
from tegk5.common import scale

from tegk5.teg_k5 import *
rng = np.random.default_rng(1)
v = normalize(rng.normal(size=(scale(200000, 100), 4, 3)))
print("Q azar (4 vectores iid en S2):", np.linalg.norm(v.mean(1), axis=1).mean())
a = [holonomy(normalize(rng.normal(size=(N, N, 3)))) for _ in range(scale(2000))]
print("alpha con r iid uniformes: %.3f +- %.3f" % (np.mean(a), np.std(a)))
