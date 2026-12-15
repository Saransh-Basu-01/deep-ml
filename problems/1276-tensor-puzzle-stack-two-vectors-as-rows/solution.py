import numpy as np

def vstack(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Stack 1-D arrays a and b as rows of a (2, n) matrix."""
    # Your code here
    mat=np.zeros((2,a.shape[0]))
    for i in range(2):
        for j in range(a.shape[0]):
            if i==0:
                mat[i][j]=a[j]
            else:
                mat[i][j]=b[j]
    return mat