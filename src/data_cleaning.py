
import pandas as pd
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Dataset paths
RAW_FILE = PROJECT_DIR / "dataset" / "raw" / "train_FD001.txt"
PROCESSED_DIR = PROJECT_DIR / "dataset" / "processed"

# Create processed folder if it does not exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Define the 26 column names
columns = (
    ["engine_id", "cycle"]
    + [f"setting_{i}" for i in range(1, 4)]
    + [f"sensor_{i}" for i in range(1, 22)]
)

# Load raw training data
data = pd.read_csv(
    RAW_FILE,
    sep=r"\s+",
    header=None,
    names=columns
)

# Calculate maximum operating cycle for each engine
max_cycles = data.groupby("engine_id")["cycle"].max()

# Calculate Remaining Useful Life (RUL)
data["RUL"] = (
    data["engine_id"].map(max_cycles) - data["cycle"]
)

# Check data quality
print("DATA CLEANING REPORT")
print("-" * 40)
print("Records:", len(data))
print("Columns:", len(data.columns))
print("Missing values:", data.isnull().sum().sum())
print("Duplicate rows:", data.duplicated().sum())

# Save processed dataset
output_file = PROCESSED_DIR / "train_FD001_clean.csv"
data.to_csv(output_file, index=False)

print("\nRUL calculation completed.")
print("Processed dataset saved to:", output_file)
print("\nFirst 5 cleaned records:")
print(data.head())
