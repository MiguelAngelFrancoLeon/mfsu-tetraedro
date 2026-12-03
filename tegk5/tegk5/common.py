import os
def scale(n, floor=2):
    """Con TEG_QUICK=1 reduce los conteos de realizaciones/sorteos (solo para probar que los scripts corren)."""
    return max(floor, n // 10) if os.environ.get("TEG_QUICK") else n
