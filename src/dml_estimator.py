import numpy as np

def compute_dml_theta(t_res, y_res):
    return float(np.sum(t_res * y_res) / np.sum(t_res ** 2))
