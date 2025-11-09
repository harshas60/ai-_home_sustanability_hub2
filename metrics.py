"""
Metrics Module
--------------
Provides utility functions to calculate metrics and performance indicators
for energy and water usage, including prediction accuracy.

Usage:
------
from metrics import calculate_efficiency, mean_absolute_error
"""

import numpy as np
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# -----------------------------
# Efficiency Metric
# -----------------------------
def calculate_efficiency(actual: float, predicted: float) -> float:
    """
    Calculate the efficiency of resource usage as a percentage.
    
    Efficiency = (Predicted / Actual) * 100
    
    Returns 100% if actual == 0
    """
    if actual == 0:
        logging.warning("Actual value is 0, returning 100% efficiency")
        return 100.0
    efficiency = (predicted / actual) * 100
    logging.info(f"Calculated efficiency: {efficiency:.2f}% (Actual: {actual}, Predicted: {predicted})")
    return efficiency

# -----------------------------
# Mean Absolute Error
# -----------------------------
def mean_absolute_error(actual_list, predicted_list):
    """
    Calculate Mean Absolute Error (MAE) between actual and predicted values.
    """
    actual_array = np.array(actual_list)
    predicted_array = np.array(predicted_list)
    mae = np.mean(np.abs(actual_array - predicted_array))
    logging.info(f"Mean Absolute Error: {mae:.4f}")
    return mae

# -----------------------------
# Root Mean Squared Error
# -----------------------------
def root_mean_squared_error(actual_list, predicted_list):
    """
    Calculate Root Mean Squared Error (RMSE) between actual and predicted values.
    """
    actual_array = np.array(actual_list)
    predicted_array = np.array(predicted_list)
    rmse = np.sqrt(np.mean((actual_array - predicted_array) ** 2))
    logging.info(f"Root Mean Squared Error: {rmse:.4f}")
    return rmse

# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    actual = [10, 12, 15, 20]
    predicted = [9, 13, 14, 18]
    
    print("Efficiency:", [calculate_efficiency(a, p) for a, p in zip(actual, predicted)])
    print("MAE:", mean_absolute_error(actual, predicted))
    print("RMSE:", root_mean_squared_error(actual, predicted))
