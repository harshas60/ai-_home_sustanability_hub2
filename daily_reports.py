import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pickle
import os
import logging
from datetime import datetime, timedelta

# ===========================
# CONFIGURATION / PATHS
# ===========================
ENERGY_MODEL_PATH = "../models/energy_model_v1.pkl"
WATER_MODEL_PATH = "../models/water_model_v1.pkl"
USAGE_DATA_PATH = "../data/processed/usage_daily.csv"

# Logging setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# ===========================
# CREATE REPORTS FOLDER
# ===========================
today_str = datetime.today().strftime("%Y-%m")
REPORTS_DIR = f"report_charts/{today_str}"
os.makedirs(REPORTS_DIR, exist_ok=True)

# ===========================
# LOAD MODELS
# ===========================
try:
    energy_model = pickle.load(open(ENERGY_MODEL_PATH, "rb"))
    water_model = pickle.load(open(WATER_MODEL_PATH, "rb"))
except FileNotFoundError:
    raise FileNotFoundError("Model file not found. Train models first in 'train_models/'")

# ===========================
# LOAD OR CREATE DATA
# ===========================
if os.path.exists(USAGE_DATA_PATH):
    data = pd.read_csv(USAGE_DATA_PATH)
    # Ensure a date column exists
    if 'date' not in data.columns:
        start_date = datetime.today() - timedelta(days=len(data)-1)
        data['date'] = [start_date + timedelta(days=i) for i in range(len(data))]
else:
    # Generate synthetic 30-day data
    days = np.arange(1, 31)
    start_date = datetime.today() - timedelta(days=29)
    data = pd.DataFrame({
        "day": days,
        "date": [start_date + timedelta(days=i) for i in range(30)],
        "temperature": np.random.uniform(20, 35, 30),
        "humidity": np.random.uniform(30, 70, 30),
        "energy_usage": np.random.uniform(2.0, 6.0, 30),
        "water_usage": np.random.uniform(100, 400, 30)
    })

# ===========================
# FUNCTIONS
# ===========================
def predict_usage(data):
    data["energy_pred"] = energy_model.predict(
        data[["day", "temperature", "humidity"]]
    )
    data["water_pred"] = water_model.predict(
        data[["day", "temperature"]]
    )
    data["energy_diff"] = data["energy_usage"] - data["energy_pred"]
    data["water_diff"] = data["water_usage"] - data["water_pred"]
    return data

def generate_charts(data, reports_dir):
    # Energy
    plt.figure(figsize=(8,5))
    plt.plot(data['date'], data['energy_usage'], label='Actual', marker='o')
    plt.plot(data['date'], data['energy_pred'], label='Predicted', linestyle='--')
    plt.title("Energy Usage - Actual vs Predicted")
    plt.xlabel("Date")
    plt.ylabel("Energy (kWh)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{reports_dir}/energy_report.png")
    plt.close()

    # Water
    plt.figure(figsize=(8,5))
    plt.plot(data['date'], data['water_usage'], label='Actual', marker='o')
    plt.plot(data['date'], data['water_pred'], label='Predicted', linestyle='--')
    plt.title("Water Usage - Actual vs Predicted")
    plt.xlabel("Date")
    plt.ylabel("Water (Liters)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{reports_dir}/water_report.png")
    plt.close()

    # Energy Difference
    plt.figure(figsize=(8,4))
    plt.bar(data['date'], data['energy_diff'], color='orange')
    plt.title("Energy Usage Difference (Actual - Predicted)")
    plt.xlabel("Date")
    plt.ylabel("Difference (kWh)")
    plt.grid(True)
    plt.savefig(f"{reports_dir}/energy_diff.png")
    plt.close()

    # Water Difference
    plt.figure(figsize=(8,4))
    plt.bar(data['date'], data['water_diff'], color='skyblue')
    plt.title("Water Usage Difference (Actual - Predicted)")
    plt.xlabel("Date")
    plt.ylabel("Difference (L)")
    plt.grid(True)
    plt.savefig(f"{reports_dir}/water_diff.png")
    plt.close()

def generate_summary(data, reports_dir):
    energy_mse = np.mean(np.square(data["energy_diff"]))
    water_mse = np.mean(np.square(data["water_diff"]))
    summary = {
        "energy_mse": round(energy_mse, 3),
        "water_mse": round(water_mse, 3),
        "avg_energy_usage": round(data["energy_usage"].mean(), 2),
        "avg_water_usage": round(data["water_usage"].mean(), 2),
        "max_energy_diff": round(data["energy_diff"].max(), 2),
        "max_water_diff": round(data["water_diff"].max(), 2)
    }
    summary_df = pd.DataFrame([summary])
    summary_df.to_csv(f"{reports_dir}/summary_report.csv", index=False)
    return summary

def future_forecast(days_ahead=7):
    forecasts = []
    last_day = max(data['day'])
    avg_temp = data['temperature'].mean()
    avg_humidity = data['humidity'].mean()
    for i in range(1, days_ahead+1):
        day = last_day + i
        date = data['date'].iloc[-1] + timedelta(days=i)
        energy_pred = energy_model.predict([[day, avg_temp, avg_humidity]])[0]
        water_pred = water_model.predict([[day, avg_temp]])[0]
        forecasts.append({
            'day': day,
            'date': date,
            'energy_pred': round(energy_pred,2),
            'water_pred': round(water_pred,2)
        })
    forecast_df = pd.DataFrame(forecasts)
    forecast_df.to_csv(f"{REPORTS_DIR}/forecast_next_{days_ahead}_days.csv", index=False)
    return forecast_df

def generate_alerts(data):
    alerts = []
    if data['energy_diff'].iloc[-1] > 1.0:
        alerts.append("⚠️ Energy usage above prediction today!")
    if data['water_diff'].iloc[-1] > 50:
        alerts.append("⚠️ Water usage above prediction today!")
    return alerts

# ===========================
# RUN PIPELINE
# ===========================
data = predict_usage(data)
generate_charts(data, REPORTS_DIR)
summary = generate_summary(data, REPORTS_DIR)
forecast = future_forecast(days_ahead=7)
alerts = generate_alerts(data)

# ===========================
# LOG STATUS
# ===========================
logging.info("✅ Reports generated successfully!")
logging.info(f"📊 Energy MSE: {summary['energy_mse']}")
logging.info(f"💧 Water MSE: {summary['water_mse']}")
logging.info(f"📁 Charts saved to: {REPORTS_DIR}/")
if alerts:
    for alert in alerts:
        logging.warning(alert)
logging.info(f"📈 Forecast saved: {REPORTS_DIR}/forecast_next_7_days.csv")
logging.info(f"📝 Summary report saved: {REPORTS_DIR}/summary_report.csv")