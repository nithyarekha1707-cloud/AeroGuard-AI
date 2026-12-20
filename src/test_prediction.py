import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Project folder
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Dataset and model paths
TEST_FILE = PROJECT_DIR / "dataset" / "raw" / "test_FD001.txt"
RUL_FILE = PROJECT_DIR / "dataset" / "raw" / "RUL_FD001.txt"
MODEL_FILE = PROJECT_DIR / "models" / "rul_random_forest.pkl"

# Define column names
columns = (
    ["engine_id", "cycle"]
    + [f"setting_{i}" for i in range(1, 4)]
    + [f"sensor_{i}" for i in range(1, 22)]
)

# Load test dataset
test_data = pd.read_csv(
    TEST_FILE,
    sep=r"\s+",
    header=None,
    names=columns
)

# Load actual RUL values
actual_rul = pd.read_csv(
    RUL_FILE,
    sep=r"\s+",
    header=None,
    names=["Actual_RUL"]
)

print("TEST DATASET LOADED SUCCESSFULLY")
print("Dataset shape:", test_data.shape)
print("Unique engines:", test_data["engine_id"].nunique())
print("Actual RUL records:", len(actual_rul))
print("Missing values:", test_data.isnull().sum().sum())
# Load trained Random Forest model
model = joblib.load(MODEL_FILE)

# Select the last recorded cycle of each engine
latest_data = (
    test_data.sort_values(["engine_id", "cycle"])
    .groupby("engine_id")
    .tail(1)
    .sort_values("engine_id")
    .reset_index(drop=True)
)

# Select the same 21 sensor features used in training
sensor_columns = [
    f"sensor_{i}" for i in range(1, 22)
]

X_test = latest_data[sensor_columns]

# Verify engine IDs match the actual RUL file order
assert latest_data["engine_id"].tolist() == list(
    range(1, len(actual_rul) + 1)
)

# Predict Remaining Useful Life
predicted_rul = model.predict(X_test)

# Create prediction results
results = pd.DataFrame({
    "Engine_ID": latest_data["engine_id"],
    "Last_Cycle": latest_data["cycle"],
    "Actual_RUL": actual_rul["Actual_RUL"],
    "Predicted_RUL": predicted_rul.round(2)
})

print("\nRUL PREDICTION COMPLETED")
print(results.head(10))
# Evaluate test model performance
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# Verify prediction results
assert len(results) == 100
assert results["Engine_ID"].tolist() == list(range(1, 101))
assert not results.isnull().any().any()

test_mae = mean_absolute_error(
    results["Actual_RUL"],
    results["Predicted_RUL"]
)

test_rmse = np.sqrt(mean_squared_error(
    results["Actual_RUL"],
    results["Predicted_RUL"]
))

print("\nTEST MODEL PERFORMANCE")
print("Test MAE:", round(test_mae, 2), "cycles")
print("Test RMSE:", round(test_rmse, 2), "cycles")
# Maintenance priority classification
def maintenance_priority(rul):
    if rul <= 30:
        return "Critical"
    elif rul <= 60:
        return "Warning"
    else:
        return "Normal"

results["Maintenance_Priority"] = (
    results["Predicted_RUL"].apply(
        maintenance_priority
    )
)

print("\nMAINTENANCE PRIORITY SUMMARY")

print(
    results["Maintenance_Priority"]
    .value_counts()
)

print("\nENGINE MAINTENANCE ANALYSIS")
print(results.head(10))
# Calculate prediction error
results["Prediction_Error"] = (
    results["Predicted_RUL"] - results["Actual_RUL"]
).round(2)

results["Absolute_Error"] = (
    results["Prediction_Error"].abs()
)

# Export prediction results for Tableau
output_file = (
    PROJECT_DIR / "outputs" / "engine_predictions.csv"
)

results.to_csv(output_file, index=False)

print("\nPREDICTION RESULTS EXPORTED SUCCESSFULLY")
print("File saved at:", output_file)
print("Total engines exported:", len(results))
# Actual vs Predicted RUL Visualization
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 7))

plt.scatter(
    results["Actual_RUL"],
    results["Predicted_RUL"],
    color="royalblue",
    alpha=0.75,
    edgecolors="black",
    label="Engine Predictions"
)

# Perfect prediction reference line
max_rul = max(
    results["Actual_RUL"].max(),
    results["Predicted_RUL"].max()
)

plt.plot(
    [0, max_rul],
    [0, max_rul],
    color="red",
    linestyle="--",
    label="Perfect Prediction"
)

plt.title(
    "Actual vs Predicted Remaining Useful Life",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Actual RUL (Cycles)")
plt.ylabel("Predicted RUL (Cycles)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

# Save graph
graph_path = (
    PROJECT_DIR / "outputs" / "graphs"
    / "actual_vs_predicted_rul.png"
)

graph_path.parent.mkdir(
    parents=True, exist_ok=True
)

plt.savefig(graph_path, dpi=300)

print("\nActual vs Predicted RUL graph saved:")
print(graph_path)

plt.show()