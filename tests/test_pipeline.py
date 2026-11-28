from src.generate_data import generate_data
from src.clean_data import REQUIRED

def test_generator_schema_and_unique_ids():
    df = generate_data(rows=100, seed=7)
    assert all(c in df.columns for c in REQUIRED)
    assert df["incident_id"].is_unique
    assert len(df) == 100
    assert set(df["area"]).issubset({"Area_A","Area_B","Area_C","Area_D","Area_E","Area_F"})
