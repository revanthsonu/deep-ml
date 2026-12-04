import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    res = np.zeros((n,n), dtype = np.float64)
    i = np.arange(n)
    res[i,i] = 1.0
    return res
