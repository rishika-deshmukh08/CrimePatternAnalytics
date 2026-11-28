"""Load cleaned synthetic records into PostgreSQL."""
import pandas as pd
from sqlalchemy import create_engine
from config import POSTGRES_URL, CLEAN_FILE

def load():
    if not POSTGRES_URL:
        raise RuntimeError("Set POSTGRES_URL environment variable first.")
    df = pd.read_csv(CLEAN_FILE)
    engine = create_engine(POSTGRES_URL)
    df.to_sql("incidents", engine, if_exists="replace", index=False, method="multi", chunksize=1000)
    print(f"Loaded {len(df):,} rows into PostgreSQL table incidents.")

if __name__ == "__main__":
    load()
