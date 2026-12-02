import math
def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    dot = sum(a*d for a,d in zip(arrow, direction))
    len = math.sqrt(sum(d*d for d in direction))
    return dot/len