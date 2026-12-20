import pandas as pd
from pathlib import Path

df = pd.read_csv(
    "dataset/processed/surveillance_cleaned.csv"
)

columns = ["speed_kmh", "altitude_ft"]

statistics = df[columns].describe()
correlation = df[columns].corr()

Path("outputs").mkdir(exist_ok=True)

statistics.to_csv(
    "outputs/surveillance_statistics.csv"
)

correlation.to_csv(
    "outputs/surveillance_correlation.csv"
)

print("DESCRIPTIVE STATISTICS")
print(statistics)

print("\nCORRELATION ANALYSIS")
print(correlation)

print("\nSTATISTICAL ANALYSIS SUCCESSFUL")
