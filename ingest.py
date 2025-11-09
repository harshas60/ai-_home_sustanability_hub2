"""
Energy and Water Data Ingestion
Saves data to CSV files (no pandas)
"""

import csv

def ingest_energy(date, temperature, humidity, usage, predicted):
    with open("energy_data.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, temperature, humidity, usage, predicted])

def ingest_water(date, temperature, usage, predicted):
    with open("water_data.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, temperature, usage, predicted])
