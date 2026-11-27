import os
from dotenv import load_dotenv

# Project Base Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

WEIGHTS_PATH = os.path.join(BASE_DIR, "weights", "best.pt")
INPUTS_DIR = os.path.join(BASE_DIR, "inputs")
OUTPUT_SNAPSHOTS_DIR = os.path.join(BASE_DIR, "outputs", "snapshots")
OUTPUT_LOGS_DIR = os.path.join(BASE_DIR, "outputs", "logs")
OUTPUT_MAPS_DIR = os.path.join(BASE_DIR, "outputs", "maps")
CARTO_API_KEY = os.getenv("CARTO_API_KEY")

# Detection Thresholds
CONFIDENCE_THRESHOLD = 0.40

# Fallback Coordinates (New Delhi Area)
DEFAULT_START_COORDS = (28.6139, 77.2090)
DEFAULT_END_COORDS = (28.6250, 77.2200)
