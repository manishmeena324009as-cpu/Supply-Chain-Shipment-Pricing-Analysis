import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_RAW_PATH = os.path.join(BASE_DIR, "data", "Raw_Data.csv")
DATA_PROCESSED_PATH = os.path.join(BASE_DIR, "data", "clean_data.csv")

REPORTS_DIR = os.path.join(BASE_DIR, "reports")

RANDOM_SEED = 42