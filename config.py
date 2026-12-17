"""Paths and constants shared by all modules."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parent
RAW_CSV = ROOT / "data" / "raw_equipment_data.csv"
CLEAN_CSV = ROOT / "data" / "cleaned_equipment_data.csv"
QUALITY_CSV = ROOT / "data" / "quality_report.csv"
DB_PATH = ROOT / "database" / "maintenance.db"
START, END = pd.Timestamp("2023-01-01"), pd.Timestamp("2025-12-31")
NOTICE = "All data is simulated. It does not come from any real facility."
