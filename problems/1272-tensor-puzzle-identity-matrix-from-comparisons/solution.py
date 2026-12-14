import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    mat=np.zeros((n,n))
    idx=np.arange(n)
    mat[idx,idx]=1.0
    return mat