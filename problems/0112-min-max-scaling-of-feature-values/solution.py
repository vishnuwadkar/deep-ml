
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    result = []
    for i in range(len(x)):
        val = (x[i]-min(x))/(max(x)-min(x))
        result.append(val)
    return result
    