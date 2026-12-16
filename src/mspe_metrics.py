import numpy as np

def calculate_mspe(actual, synthetic):
    return float(np.mean((actual - synthetic) ** 2))

def calculate_rmse(actual, synthetic):
    return float(np.sqrt(calculate_mspe(actual, synthetic)))
