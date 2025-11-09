"""
CLI Utility: Seed Database
--------------------------
Populate the database with sample energy and water usage data for testing.
"""

from datetime import datetime, timedelta
from backend.db.database import init_db, SessionLocal, EnergyUsage, WaterUsage
import random
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def seed_sample_data(days: int = 30):
    """
    Seed energy and water usage data for the last 'days' days.
    """
    init_db()
    db = SessionLocal()
    try:
        today = datetime.today().date()
        for i in range(days):
            date = today - timedelta(days=i)
            # Energy usage: random 3-12 kWh
            energy = EnergyUsage(
                date=date,
                temperature=random.uniform(25, 35),
                humidity=random.uniform(40, 70),
                usage=random.uniform(3, 12)
            )
            db.add(energy)

            # Water usage: random 200-600 liters
            water = WaterUsage(
                date=date,
                temperature=random.uniform(25, 35),
                usage=random.uniform(200, 600)
            )
            db.add(water)

        db.commit()
        logging.info(f"✅ Seeded {days} days of sample energy and water data")
    except Exception as e:
        db.rollback()
        logging.error(f"❌ Error seeding data: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_sample_data(30)  # Default: 30 days
