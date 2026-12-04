import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    res = np.zeros((n,n), dtype = np.float64)
    i = np.arange(n)
    return (i[:, None] <= i[None, :]).astype(np.float64)
