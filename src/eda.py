
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import seaborn as sns
# Set project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "dataset" / "processed" / "train_FD001_clean.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs" / "graphs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
data = pd.read_csv(DATA_FILE)

print("=" * 45)
print("AEROSPACE ENGINE - EDA REPORT")
print("=" * 45)

# Dataset overview
print("\nTotal records:", len(data))
print("Total engines:", data["engine_id"].nunique())
print("Total columns:", len(data.columns))

# RUL statistics
print("\nRUL statistical summary:")
print(data["RUL"].describe())

# Sensor variability
sensor_columns = [f"sensor_{i}" for i in range(1, 22)]
sensor_std = data[sensor_columns].std().sort_values(ascending=False)
print("\nTop 5 sensors by standard deviation:")
print(sensor_std.head(5))

# Sensor correlation analysis with RUL

correlation = data[sensor_columns + ["RUL"]].corr()

top_sensors = (
    correlation["RUL"]
    .drop("RUL")
    .abs()
    .sort_values(ascending=False)
    .head(10)
    .index
    .tolist()
)

selected_columns = top_sensors + ["RUL"]

plt.figure(figsize=(12, 8))

sns.heatmap(
    correlation.loc[selected_columns, selected_columns],
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Top 10 Sensor Correlations with RUL")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "sensor_correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Sensor correlation analysis completed!")
# RUL distribution chart
plt.figure(figsize=(10, 5))
plt.hist(data["RUL"], bins=30, edgecolor="black")
plt.title("Distribution of Remaining Useful Life")
plt.xlabel("RUL (operating cycles)")
plt.ylabel("Number of observations")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "rul_distribution.png", dpi=300)
plt.show()

print("\nEDA completed successfully!")
print("Graph saved in:", OUTPUT_DIR)

