import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    n = a.shape[0]
    out = np.zeros(n, dtype=a.dtype)
    out[0] = a[0]
    for i in range(1, n):
        out[i] = a[i] - a[i - 1]
    return out

