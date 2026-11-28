from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
RAW_FILE = RAW_DIR / "incidents.csv"
CLEAN_FILE = PROCESSED_DIR / "incidents_clean.csv"
SUMMARY_FILE = PROCESSED_DIR / "area_time_summary.csv"

POSTGRES_URL = os.getenv("POSTGRES_URL", "")
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "crime_pattern_analytics")
S3_BUCKET = os.getenv("S3_BUCKET", "")
