import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    ones_lower=np.triu(np.ones((a.shape[0], a.shape[0]), dtype=int))
    ans=a @ ones_lower
    return ans

