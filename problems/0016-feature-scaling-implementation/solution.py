import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    mean = np.mean(data, axis = 0)
    std = np.std(data , axis = 0, ddof = 0)

    standardized_data = (data-mean)/std

    minm = np.min(data, axis =0)
    maxm = np.max(data, axis =0)

    normalized_data = (data-minm)/(maxm-minm)
    
    return standardized_data, normalized_data