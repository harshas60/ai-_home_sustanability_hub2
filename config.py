"""
Configuration Module
--------------------
Centralized configuration for AI Home Sustainability Hub backend.
Includes database URI, scheduler settings, ML model paths, and thresholds.
"""

import os

# -----------------------------
# General
# -----------------------------
DEBUG = True
HOST = "0.0.0.0"
PORT = 5000

# -----------------------------
# Database Configuration
# -----------------------------
DB_NAME = os.environ.get("DB_NAME", "sustainability.db")
DB_PATH = os.environ.get("DB_PATH", os.path.join(os.path.dirname(__file__), DB_NAME))
SQLALCHEMY_DATABASE_URI = f"sqlite:///{DB_PATH}"
SQLALCHEMY_TRACK_MODIFICATIONS = False

# -----------------------------
# Scheduler Configuration
# -----------------------------
SCHEDULER_API_ENABLED = True
DAILY_NOTIFICATION_HOUR = 20  # 8 PM
DAILY_REPORT_HOUR = 21        # 9 PM

# -----------------------------
# ML Models Path
# -----------------------------
MODELS_DIR = os.path.join(os.path.dirname(__file__), "../models")
ENERGY_MODEL_PATH = os.path.join(MODELS_DIR, "energy_model.pkl")
WATER_MODEL_PATH = os.path.join(MODELS_DIR, "water_model.pkl")

# -----------------------------
# Thresholds for Alerts
# -----------------------------
ENERGY_THRESHOLD = float(os.environ.get("ENERGY_THRESHOLD", 10.0))  # kWh/day
WATER_THRESHOLD = float(os.environ.get("WATER_THRESHOLD", 500.0))   # Liters/day

# -----------------------------
# Logging Configuration
# -----------------------------
LOG_FILE = os.path.join(os.path.dirname(__file__), "../logs/app.log")
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")

# -----------------------------
# Other Settings
# -----------------------------
DEFAULT_FORECAST_DAYS = int(os.environ.get("DEFAULT_FORECAST_DAYS", 7))
