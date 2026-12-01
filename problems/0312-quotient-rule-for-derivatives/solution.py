import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    def eval(coeffs, x):
        res = 0.0
        for c in coeffs:
            res = res*x + c
        return res
    
    def derivative(coeffs):
        n = len(coeffs)-1
        return [c*(n-i) for i,c in enumerate(coeffs)][:-1]

    g,h = eval(g_coeffs,x), eval(h_coeffs,x)
    if h == 0:
        raise ZeroDivisionError("h(x) = 0, here f is undefined")
    
    dg, dh = eval(derivative(g_coeffs),x) , eval(derivative(h_coeffs),x)

    return (dg*h - g*dh)/h**2
    