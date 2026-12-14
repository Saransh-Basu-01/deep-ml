import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    mat=np.zeros((n,n))
    for i in range(mat.shape[0]):
        for j in range(mat.shape[0]):
            if i<=j:
                mat[i][j]=1.0
            else:
                mat[i][j]=0.0
    return mat