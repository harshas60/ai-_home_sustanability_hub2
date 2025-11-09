"""
Notifier Module
---------------
Sends notifications or creates alerts for over-usage of energy or water.

Usage:
------
from notifier import check_and_notify
"""

from backend.db.database import SessionLocal, Alerts, EnergyUsage, WaterUsage
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# -----------------------------
# Thresholds (can be configured)
# -----------------------------
ENERGY_THRESHOLD = 10.0  # kWh per day
WATER_THRESHOLD = 500.0  # Liters per day

# -----------------------------
# Notifier Function
# -----------------------------
def check_and_notify():
    """
    Check latest usage against thresholds and create alerts if necessary.
    """
    db = SessionLocal()
    try:
        today = datetime.today().date()

        # Get latest energy usage
        latest_energy = db.query(EnergyUsage).filter(EnergyUsage.date == today).first()
        if latest_energy and latest_energy.usage > ENERGY_THRESHOLD:
            message = f"Energy usage is high today: {latest_energy.usage} kWh"
            alert = Alerts(date=datetime.now(), type="energy", message=message)
            db.add(alert)
            db.commit()
            logging.warning(f"⚠️ {message}")

        # Get latest water usage
        latest_water = db.query(WaterUsage).filter(WaterUsage.date == today).first()
        if latest_water and latest_water.usage > WATER_THRESHOLD:
            message = f"Water usage is high today: {latest_water.usage} Liters"
            alert = Alerts(date=datetime.now(), type="water", message=message)
            db.add(alert)
            db.commit()
            logging.warning(f"⚠️ {message}")

        logging.info("✅ Notification check completed.")

    except Exception as e:
        db.rollback()
        logging.error(f"❌ Error in notifier: {e}")
    finally:
        db.close()


# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    check_and_notify()
