import pandas as pd
import numpy as np
from pathlib import Path

rng = np.random.default_rng(42)
n = 10000

df = pd.DataFrame({
    "event_id": range(1, n + 1),
    "timestamp": pd.date_range(
        "2026-01-01", periods=n, freq="5min"
    ),
    "aircraft_id": rng.integers(1, 101, n),
    "operational_zone": rng.choice(
        ["North", "South", "East", "West", "Central"], n
    ),
    "speed_kmh": rng.integers(400, 950, n),
    "altitude_ft": rng.integers(10000, 42000, n),
    "incident_severity": rng.choice(
        ["Normal", "Low", "Medium", "High"],
        n, p=[0.75, 0.15, 0.07, 0.03]
    )
})

df["anomaly_flag"] = (
    df["incident_severity"].isin(["Medium", "High"])
).astype(int)

df["data_source"] = "Synthetic"

Path("dataset/raw").mkdir(parents=True, exist_ok=True)

df.to_csv(
    "dataset/raw/surveillance_data.csv",
    index=False
)

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print(df.head())
print("SURVEILLANCE DATA CREATED SUCCESSFULLY")
