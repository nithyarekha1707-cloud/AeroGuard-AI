
import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "dataset" / "processed" / "train_FD001_clean.csv"
MODEL_DIR = PROJECT_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load processed dataset
data = pd.read_csv(DATA_FILE)

print("Dataset shape:", data.shape)
print("Unique engines:", data["engine_id"].nunique())

# Select sensor features
sensor_columns = [f"sensor_{i}" for i in range(1, 22)]

# Features and target
X = data[sensor_columns]
y = data["RUL"]

# Split by engine to prevent data leakage
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=42
)

train_idx, val_idx = next(
    splitter.split(X, y, groups=data["engine_id"])
)

X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]

print("Training records:", len(X_train))
print("Validation records:", len(X_val))

# Train Random Forest model
model = RandomForestRegressor(
    n_estimators=150,
    max_depth=12,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_val)

# Evaluate model
mae = mean_absolute_error(y_val, predictions)
rmse = np.sqrt(mean_squared_error(y_val, predictions))

print("\nMODEL PERFORMANCE")
print("MAE:", round(mae, 2), "cycles")
print("RMSE:", round(rmse, 2), "cycles")

# Save model
model_path = MODEL_DIR / "rul_random_forest.pkl"
joblib.dump(model, model_path)

print("\nModel saved successfully:", model_path)
# Sensor importance analysis
importance = pd.DataFrame({
    "Sensor": sensor_columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)
# Create sensor importance visualization

top_sensors = importance.head(10).sort_values(
    by="Importance",
    ascending=True
)

plt.figure(figsize=(10, 6))

plt.barh(
    top_sensors["Sensor"],
    top_sensors["Importance"]
)

plt.title("Top 10 Sensor Importance - RUL Prediction")
plt.xlabel("Feature Importance")
plt.ylabel("Sensor")

plt.tight_layout()

graph_path = PROJECT_DIR / "outputs" / "graphs" / "sensor_importance.png"

plt.savefig(graph_path, dpi=300, bbox_inches="tight")
plt.show()

print("Sensor importance graph saved:", graph_path)
print("\nTOP 10 IMPORTANT SENSORS")
print(importance.head(10))

# Save sensor importance
importance.to_csv(
    PROJECT_DIR / "outputs" / "sensor_importance.csv",
    index=False
)
