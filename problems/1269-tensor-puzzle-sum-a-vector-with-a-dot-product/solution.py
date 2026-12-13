import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    l=np.arange(np.shape(a)[0])**0
    return np.dot(a,l)