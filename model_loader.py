import pickle
import os
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Default paths to models
ENERGY_MODEL_PATH = os.path.join(os.path.dirname(__file__), '../../models/energy_model.pkl')
WATER_MODEL_PATH = os.path.join(os.path.dirname(__file__), '../../models/water_model.pkl')

class ModelLoader:
    """
    Class to load ML models for AI Home Sustainability Hub
    """
    def __init__(self, energy_model_path=ENERGY_MODEL_PATH, water_model_path=WATER_MODEL_PATH):
        self.energy_model_path = energy_model_path
        self.water_model_path = water_model_path
        self.energy_model = None
        self.water_model = None

    def load_energy_model(self):
        if not os.path.exists(self.energy_model_path):
            raise FileNotFoundError(f"Energy model not found at {self.energy_model_path}")
        with open(self.energy_model_path, "rb") as f:
            self.energy_model = pickle.load(f)
        logging.info("✅ Energy model loaded successfully.")
        return self.energy_model

    def load_water_model(self):
        if not os.path.exists(self.water_model_path):
            raise FileNotFoundError(f"Water model not found at {self.water_model_path}")
        with open(self.water_model_path, "rb") as f:
            self.water_model = pickle.load(f)
        logging.info("✅ Water model loaded successfully.")
        return self.water_model

    def load_all_models(self):
        """
        Load both energy and water models
        """
        self.load_energy_model()
        self.load_water_model()
        return self.energy_model, self.water_model

# ===========================
# Example Usage
# ===========================
if __name__ == "__main__":
    loader = ModelLoader()
    energy_model, water_model = loader.load_all_models()
