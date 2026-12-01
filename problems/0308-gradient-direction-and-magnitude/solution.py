import math
def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    magnitude = math.sqrt(sum(g**2 for g in gradient))

    if magnitude == 0:
        zeroes = [0.0] * len(gradient)
        return {'magnitude':0.0, 'direction': zeroes, 'descent_direction':list(zeroes)}
    
    direction = [g/magnitude for g in gradient]
    descent_direction = [-d if d!=0 else 0.0 for d in direction]

    return {
        'magnitude': magnitude, 
        'direction' : direction,
        'descent_direction': descent_direction
    }