"""
Data preprocessing without pandas
"""

import numpy as np

def preprocess_energy_data(arr: np.ndarray):
    # Example: normalize all numeric columns
    return arr / np.max(arr, axis=0)

def preprocess_water_data(arr: np.ndarray):
    return arr / np.max(arr, axis=0)
