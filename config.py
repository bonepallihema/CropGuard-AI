from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
MODEL_DIR = ROOT_DIR / "models"
MODEL_PATH = MODEL_DIR / "crop_disease_model.pth"
CLASS_MAPPING_PATH = MODEL_DIR / "class_mapping.json"
LOGO_PATH = ROOT_DIR / "assets" / "logo.png"

DEFAULT_EPOCHS = 3
DEFAULT_BATCH_SIZE = 32
DEFAULT_LR = 1e-3
MAX_SAMPLES_PER_CLASS = 300
CLASS_NAMES = []

# Weather APIs
GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
