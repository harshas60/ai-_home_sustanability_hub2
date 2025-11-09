"""
AI Home Sustainability Hub - API Routes Package
------------------------------------------------

This file initializes and registers all Flask routes for the backend.
It includes endpoints for:
- Energy and water usage data
- Predictions and forecasts
- Analytics and reports
- Alerts
"""

from flask import Flask
from .energy_routes import energy_bp
from .water_routes import water_bp
from .alerts_routes import alerts_bp

def register_routes(app: Flask):
    """
    Register all blueprints (routes) to the Flask app.
    """
    app.register_blueprint(energy_bp, url_prefix="/api/energy")
    app.register_blueprint(water_bp, url_prefix="/api/water")
    app.register_blueprint(alerts_bp, url_prefix="/api/alerts")
    return app
