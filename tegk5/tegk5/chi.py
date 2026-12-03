"""Holonomia geodesica sobre S^2: angulo solido del triangulo esferico."""
import numpy as np

def min_rot(u, v):
    c = np.dot(u, v); w = np.cross(u, v); s = np.linalg.norm(w)
    if s < 1e-12: return np.eye(3)
    k = w / s; K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    th = np.arctan2(s, c)
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K

def solid_angle(v1, v2, v3):
    det = abs(np.dot(v1, np.cross(v2, v3)))
    return 2 * np.arctan2(det, 1 + v1 @ v2 + v2 @ v3 + v3 @ v1)

def rot_angle(H):
    return np.arccos(np.clip((np.trace(H) - 1) / 2, -1, 1))
