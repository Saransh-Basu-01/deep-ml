import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here
    l=[]
    for i in range(n):
        l.append(1)
    return np.array(l)
