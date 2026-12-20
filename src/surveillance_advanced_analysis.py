import pandas as pd

df = pd.read_csv(
    "dataset/processed/surveillance_cleaned.csv"
)

# Weekday and weekend analysis
df["timestamp"] = pd.to_datetime(df["timestamp"])

df["day_type"] = df["timestamp"].dt.dayofweek.map(
    lambda x: "Weekend" if x >= 5 else "Weekday"
)

day_summary = df.groupby("day_type").agg(
    Total_Events=("event_id", "count"),
    Average_Speed=("speed_kmh", "mean"),
    Average_Altitude=("altitude_ft", "mean"),
    Total_Anomalies=("anomaly_flag", "sum")
).round(2)

day_summary["Anomaly_Percentage"] = (
    day_summary["Total_Anomalies"] /
    day_summary["Total_Events"] * 100
).round(2)

day_summary.to_csv(
    "outputs/surveillance_day_analysis.csv"
)

# Outlier analysis using IQR
results = []

for column in ["speed_kmh", "altitude_ft"]:
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]

    results.append({
        "Metric": column,
        "Lower_Bound": lower,
        "Upper_Bound": upper,
        "Outlier_Count": len(outliers)
    })

outlier_summary = pd.DataFrame(results)

outlier_summary.to_csv(
    "outputs/surveillance_outlier_analysis.csv",
    index=False
)

print("WEEKDAY AND WEEKEND ANALYSIS")
print(day_summary)

print("\nOUTLIER ANALYSIS")
print(outlier_summary)

print("\nADVANCED ANALYSIS SUCCESSFUL")
