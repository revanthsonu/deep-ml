import math
def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    return math.sqrt(sum((f-a)**2 for f,a in zip(forecast, actual)) / len(actual))
