import polars as pl
from pathlib import Path

base = Path(__file__).resolve().parents[1]

df = pl.read_csv(
    base / "dataset/processed/train_FD001_clean.csv"
)

print("Original dataset:", df.shape)
print("Missing values:", df.null_count())

cleaned = df.unique(maintain_order=True).drop_nulls()

print("Cleaned dataset:", cleaned.shape)
print("Removed records:", df.height - cleaned.height)

cleaned.write_csv(
    base / "dataset/processed/polars_cleaned.csv"
)

print("POLARS CLEANING SUCCESSFUL")
report = pl.DataFrame({
    "Metric": [
        "Original Records",
        "Cleaned Records",
        "Total Columns",
        "Missing Values",
        "Duplicate Records",
        "Removed Records"
    ],
    "Value": [
        df.height,
        cleaned.height,
        df.width,
        sum(df.null_count().row(0)),
        df.height - df.unique().height,
        df.height - cleaned.height
    ]
})

report.write_csv(
    base / "outputs/polars_quality_report.csv"
)

print(report)
print("QUALITY REPORT GENERATED SUCCESSFULLY")
