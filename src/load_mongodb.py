"""Load cleaned synthetic records as flexible MongoDB documents."""
import pandas as pd
from pymongo import MongoClient
from config import MONGODB_URI, MONGODB_DATABASE, CLEAN_FILE

def load():
    df = pd.read_csv(CLEAN_FILE)
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    collection = client[MONGODB_DATABASE]["incidents"]
    collection.delete_many({"source": {"$regex": "^Synthetic "}})
    docs = df.to_dict(orient="records")
    if docs:
        collection.insert_many(docs)
    print(f"Loaded {len(docs):,} documents into MongoDB.")
    client.close()

if __name__ == "__main__":
    load()
