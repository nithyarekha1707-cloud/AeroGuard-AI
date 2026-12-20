import polars as pl
from pathlib import Path

df = pl.read_csv(
    "dataset/raw/surveillance_data.csv",
    try_parse_dates=True
)

original_count = df.height

print("Original Records:", original_count)
print("Missing Values:", sum(df.null_count().row(0)))
print("Duplicate Records:", df.height - df.unique().height)

df = df.drop_nulls().unique()

df = df.filter(
    (pl.col("speed_kmh") > 0) &
    (pl.col("altitude_ft") >= 0)
)

df = df.with_columns(
    pl.col("operational_zone").str.strip_chars(),
    pl.col("incident_severity").str.strip_chars(),
    pl.col("timestamp").dt.hour().alias("hour"),
    pl.col("timestamp").dt.date().alias("event_date")
)

Path("dataset/processed").mkdir(
    parents=True, exist_ok=True
)

df.sort("event_id").write_csv(
    "dataset/processed/surveillance_cleaned.csv"
)

print("Cleaned Records:", df.height)
print("Total Columns:", df.width)
print("Removed Records:", original_count - df.height)
print("SURVEILLANCE CLEANING SUCCESSFUL")
