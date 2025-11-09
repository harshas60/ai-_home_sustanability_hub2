"""
AI Home Sustainability Hub - Flask Backend (CSV version)
-------------------------------------------------------
"""

from flask import Flask, request, jsonify
from pathlib import Path
import csv
import sys

# Ensure parent folder is in path to import database.py
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from database import init_db, add_energy, add_water, get_alerts

app = Flask(__name__)

# Initialize CSV files
init_db()

# -----------------------------
# Health Check
# -----------------------------
@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "message": "CSV-based AI Home Sustainability Hub running"})

# -----------------------------
# Energy Routes
# -----------------------------
@app.route("/api/energy/ingest", methods=["POST"])
def energy_ingest():
    data = request.get_json()
    try:
        add_energy(data)
        return jsonify({"status": "success", "message": "Energy data ingested"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@app.route("/api/energy/trends", methods=["GET"])
def energy_trends():
    file_path = Path("energy_data.csv")
    if not file_path.exists():
        return jsonify([])
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        return jsonify(list(reader))

# -----------------------------
# Water Routes
# -----------------------------
@app.route("/api/water/ingest", methods=["POST"])
def water_ingest():
    data = request.get_json()
    try:
        add_water(data)
        return jsonify({"status": "success", "message": "Water data ingested"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@app.route("/api/water/trends", methods=["GET"])
def water_trends():
    file_path = Path("water_data.csv")
    if not file_path.exists():
        return jsonify([])
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        return jsonify(list(reader))

# -----------------------------
# Alerts Routes
# -----------------------------
@app.route("/api/alerts", methods=["GET"])
def alerts():
    return jsonify(get_alerts())

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
