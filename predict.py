"""
Simple prediction stub (replace with ML model later)
"""

import numpy as np

def predict_energy(arr: np.ndarray):
    # Example: return previous usage + random noise
    return arr[:, 2] + np.random.normal(0, 0.1, arr.shape[0])

def predict_water(arr: np.ndarray):
    return arr[:, 1] + np.random.normal(0, 0.05, arr.shape[0])
