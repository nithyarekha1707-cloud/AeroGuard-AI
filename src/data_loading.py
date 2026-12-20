
import pandas as pd
from pathlib import Path

# Define the dataset location
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "dataset" / "raw"

# Define column names for the NASA C-MAPSS dataset
columns = (
    ["engine_id", "cycle"]
    + [f"setting_{i}" for i in range(1, 4)]
    + [f"sensor_{i}" for i in range(1, 22)]
)

# Load the training dataset
train_data = pd.read_csv(
    DATA_PATH / "train_FD001.txt",
    sep=r"\s+",
    header=None,
    names=columns
)

# Display basic information
print("NASA C-MAPSS TRAINING DATA")
print("-" * 40)
print("Dataset shape:", train_data.shape)

print("\nFirst 5 rows:")
print(train_data.head())

print("\nDataset information:")
train_data.info()

print("\nMissing values:")
print(train_data.isnull().sum().sum())


