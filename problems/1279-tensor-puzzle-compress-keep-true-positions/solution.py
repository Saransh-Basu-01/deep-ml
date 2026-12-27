import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    result = np.zeros_like(v)
    selected = v[g]
    result[:selected.size] = selected
    return result

