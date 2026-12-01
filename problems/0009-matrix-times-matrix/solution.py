import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if not a or not b or any(len(row)!= len(b) for row in a):
        return -1
    p = len(b[0])
    if any(len(row) != p for row in b):
        return -1
    
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    
    