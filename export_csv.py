"""
CLI Utility: Export Database to CSV
-----------------------------------
Exports energy, water, and alerts data from the database into CSV files.
"""

import os
import pandas as pd
from backend.db.database import get_db, EnergyUsage, WaterUsage, Alerts
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

EXPORT_DIR = os.path.join(os.path.dirname(__file__), "../../exports")
os.makedirs(EXPORT_DIR, exist_ok=True)


def export_table_to_csv(table_class, filename: str):
    db = get_db()
    try:
        records = db.query(table_class).all()
        if not records:
            logging.warning(f"No records found for {table_class.__name__}")
            return
        data = [r.__dict__ for r in records]
        # Remove SQLAlchemy internal key
        for row in data:
            row.pop("_sa_instance_state", None)
        df = pd.DataFrame(data)
        csv_path = os.path.join(EXPORT_DIR, filename)
        df.to_csv(csv_path, index=False)
        logging.info(f"✅ Exported {table_class.__name__} to {csv_path}")
    except Exception as e:
        logging.error(f"❌ Error exporting {table_class.__name__}: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    export_table_to_csv(EnergyUsage, "energy_usage.csv")
    export_table_to_csv(WaterUsage, "water_usage.csv")
    export_table_to_csv(Alerts, "alerts.csv")
