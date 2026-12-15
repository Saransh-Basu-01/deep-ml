import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    # Your code here
    final_l=[]
    initial_l=list(A)
    for l in initial_l:
        for n in l:
            final_l.append(n)
    return np.array(final_l)
