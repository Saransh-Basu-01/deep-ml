import numpy as np

def flip(a: np.ndarray) -> np.ndarray:
    """Reverse 1-D array a without slicing a[::-1]."""
    # Your code here
    idx = np.arange(a.size - 1, -1, -1)   # [n-1, n-2, ..., 0]
    return a[idx]