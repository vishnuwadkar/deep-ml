import math
def wrongness(forecast, actual):
    result = 0
    for i in range(len(forecast)):
        result += (actual[i]- forecast[i])**2 
    return (result/len(forecast))
