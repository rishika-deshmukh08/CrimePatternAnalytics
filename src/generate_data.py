"""Generate fictional, non-personal incident records for learning."""
from datetime import date, timedelta
from pathlib import Path
import numpy as np
import pandas as pd
from config import RAW_DIR, RAW_FILE

def generate_data(rows: int = 5000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    areas = np.array(["Area_A", "Area_B", "Area_C", "Area_D", "Area_E", "Area_F"])
    # Fictional weights intentionally create different aggregate counts for demo purposes.
    area = rng.choice(areas, size=rows, p=[.28, .22, .18, .14, .10, .08])
    start = date(2025, 1, 1)
    days = rng.integers(0, 365, size=rows)
    dates = [start + timedelta(days=int(d)) for d in days]
    hour_weights = np.array(
        [.02,.01,.01,.01,.01,.02,.03,.04,.05,.05,.05,.05,
         .05,.05,.05,.05,.05,.05,.06,.07,.08,.07,.05,.03], dtype=float)
    hour_weights = hour_weights / hour_weights.sum()
    hours = rng.choice(np.arange(24), size=rows, p=hour_weights)
    mins = rng.integers(0, 60, size=rows)
    kinds = rng.choice(
        ["Theft", "Vehicle-related report", "Property damage", "Robbery report"],
        size=rows, p=[.42, .25, .23, .10]
    )
    # These coordinates are fictional placeholders and do not represent real places.
    centers = {
        "Area_A": (19.10, 72.80), "Area_B": (19.12, 72.84),
        "Area_C": (19.08, 72.86), "Area_D": (19.15, 72.82),
        "Area_E": (19.06, 72.78), "Area_F": (19.18, 72.88)
    }
    lat, lon = [], []
    for a in area:
        x, y = centers[a]
        lat.append(x + rng.normal(0, .003))
        lon.append(y + rng.normal(0, .003))
    df = pd.DataFrame({
        "incident_id": [f"SYN-{i:06d}" for i in range(1, rows + 1)],
        "incident_date": dates,
        "incident_time": [f"{h:02d}:{m:02d}:00" for h, m in zip(hours, mins)],
        "area": area,
        "incident_type": kinds,
        "latitude": np.round(lat, 6),
        "longitude": np.round(lon, 6),
        "source": rng.choice(["Synthetic station feed", "Synthetic citizen report"], rows)
    })
    return df

if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    df = generate_data()
    df.to_csv(RAW_FILE, index=False)
    print(f"Generated {len(df):,} fictional records: {RAW_FILE}")
