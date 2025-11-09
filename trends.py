"""
Return trends using CSV
"""

import csv

def get_energy_trends(days=30):
    data = []
    try:
        with open("energy_data.csv") as f:
            reader = csv.reader(f)
            for row in reader:
                data.append({
                    "date": row[0],
                    "temperature": row[1],
                    "humidity": row[2],
                    "usage": row[3],
                    "predicted": row[4]
                })
    except FileNotFoundError:
        return []
    return data[-days:]

def get_water_trends(days=30):
    data = []
    try:
        with open("water_data.csv") as f:
            reader = csv.reader(f)
            for row in reader:
                data.append({
                    "date": row[0],
                    "temperature": row[1],
                    "usage": row[2],
                    "predicted": row[3]
                })
    except FileNotFoundError:
        return []
    return data[-days:]
