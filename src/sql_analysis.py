
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "dataset" / "processed" / "train_FD001_clean.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_FILE = OUTPUT_DIR / "aerospace_maintenance.db"

# Load processed dataset
data = pd.read_csv(DATA_FILE)

# Create SQLite database
connection = sqlite3.connect(DATABASE_FILE)

# Store dataset in SQL table
data.to_sql(
    "engine_sensor_data",
    connection,
    if_exists="replace",
    index=False
)

print("=" * 55)
print("AEROSPACE ENGINE - SQL ANALYSIS REPORT")
print("=" * 55)

# Query 1: Total number of engine records
query1 = """
SELECT COUNT(*) AS total_records
FROM engine_sensor_data;
"""

print("\n1. TOTAL ENGINE RECORDS")
print(pd.read_sql_query(query1, connection))

# Query 2: Number of unique engines
query2 = """
SELECT COUNT(DISTINCT engine_id) AS total_engines
FROM engine_sensor_data;
"""

print("\n2. TOTAL NUMBER OF ENGINES")
print(pd.read_sql_query(query2, connection))

# Query 3: Average RUL for each engine
query3 = """
SELECT
    engine_id,
    ROUND(AVG(RUL), 2) AS average_rul,
    MIN(RUL) AS minimum_rul,
    MAX(RUL) AS maximum_rul
FROM engine_sensor_data
GROUP BY engine_id
ORDER BY average_rul ASC
LIMIT 10;
"""

print("\n3. 10 ENGINES WITH LOWEST AVERAGE RUL")
print(pd.read_sql_query(query3, connection))

# Query 4: Engine records grouped by maintenance risk
query4 = """
SELECT
    CASE
        WHEN RUL <= 30 THEN 'High Risk'
        WHEN RUL <= 90 THEN 'Medium Risk'
        ELSE 'Low Risk'
    END AS risk_category,
    COUNT(*) AS record_count
FROM engine_sensor_data
GROUP BY risk_category
ORDER BY record_count DESC;
"""

print("\n4. ENGINE RISK CATEGORY SUMMARY")
print(pd.read_sql_query(query4, connection))

# Query 5: Average sensor readings
query5 = """
SELECT
    ROUND(AVG(sensor_2), 3) AS avg_sensor_2,
    ROUND(AVG(sensor_9), 3) AS avg_sensor_9,
    ROUND(AVG(sensor_11), 3) AS avg_sensor_11,
    ROUND(AVG(sensor_14), 3) AS avg_sensor_14
FROM engine_sensor_data;
"""

print("\n5. SELECTED SENSOR AVERAGES")
print(pd.read_sql_query(query5, connection))

# Save risk summary for Power BI
risk_summary = pd.read_sql_query(query4, connection)
risk_summary.to_csv(
    OUTPUT_DIR / "sql_risk_summary.csv",
    index=False
)

connection.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")
print(f"Database saved at: {DATABASE_FILE}")
print("Risk summary exported to outputs/sql_risk_summary.csv")
