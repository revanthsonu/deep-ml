import math
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    dot = sum(a * d for a,d in zip(v,L)) / sum(b*b for b in L)
    return [round(dot*b,3 )+ 0.0 for b in L]
    