"""Validate, clean and aggregate fictional incident data."""
import pandas as pd
from config import RAW_FILE, CLEAN_FILE, SUMMARY_FILE, PROCESSED_DIR

REQUIRED = ["incident_id", "incident_date", "incident_time", "area", "incident_type"]

def clean_and_summarize(input_file=RAW_FILE):
    df = pd.read_csv(input_file)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df = df.drop_duplicates(subset=["incident_id"]).copy()
    df["incident_date"] = pd.to_datetime(df["incident_date"], errors="coerce")
    df["incident_time"] = pd.to_datetime(df["incident_time"], format="%H:%M:%S", errors="coerce").dt.time
    df = df.dropna(subset=REQUIRED)
    df["hour"] = pd.to_datetime(df["incident_time"].astype(str), format="%H:%M:%S").dt.hour
    df["month"] = df["incident_date"].dt.month
    summary = (df.groupby(["area", "hour"], as_index=False)
                 .size().rename(columns={"size": "reported_incident_count"}))
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_FILE, index=False)
    summary.to_csv(SUMMARY_FILE, index=False)
    print(f"Clean records: {len(df):,}")
    print(f"Saved: {CLEAN_FILE}")
    print(f"Saved: {SUMMARY_FILE}")
    return df, summary

if __name__ == "__main__":
    clean_and_summarize()
