# AeroGuard AI – Aerospace Intelligence

## Project Overview

AeroGuard AI is an aerospace surveillance analysis and predictive maintenance project designed to monitor aircraft engine health, predict Remaining Useful Life (RUL), identify high-risk engines and support maintenance decision-making.

## Project Objectives

- Analyse aircraft engine sensor data.
- Predict Remaining Useful Life using machine learning.
- Identify critical, warning and normal engines.
- Analyse aerospace surveillance data.
- Develop interactive Tableau dashboards.
- Integrate data engineering workflows and REST APIs.

## Technologies Used

- Python
- Pandas, NumPy and Polars
- Scikit-learn
- SQL and SQLite
- DuckDB
- PySpark
- dbt
- Prefect
- FastAPI
- Postman
- Tableau Public
- Git and GitHub
- Visual Studio Code

## Dataset

NASA C-MAPSS Turbofan Engine Degradation Dataset (FD001) and aerospace surveillance data.

## Machine Learning

Random Forest Regression is used to predict engine Remaining Useful Life.

## Key Results

| Metric | Value |
|---|---:|
| Total Engines | 100 |
| Critical Engines | 18 |
| Warning Engines | 15 |
| Normal Engines | 67 |
| Average Predicted RUL | 95.90 cycles |
| Mean Absolute Error | 24.71 |
| Root Mean Squared Error | 33.58 |

## Interactive Tableau Dashboards

1. Aerospace Fleet Overview
2. Predictive Maintenance Analysis
3. Model Performance Analysis

[View Tableau Dashboard Link](tableau/Tableau_Dashboard_Link.txt)

## REST API Endpoints

- `/`
- `/health`
- `/engines`
- `/fleet-health`
- `/maintenance-risk`
- `/surveillance`

All six endpoints returned HTTP 200 during local PowerShell verification. A Postman collection was also prepared.

## Project Structure

- `dataset/` – Raw and processed datasets
- `src/` – Python analysis and prediction scripts
- `models/` – Machine learning and SQL models
- `outputs/` – Analytical results and predictions
- `spark/` – PySpark processing
- `dbt_project/` – Data transformation workflows
- `prefect_flows/` – Workflow orchestration
- `sql/` – SQL analysis
- `postman/` – API collection
- `tableau/` – Published dashboard link
- `docs/` – Project documentation and ER diagram

## Conclusion

AeroGuard AI demonstrates the integration of data analytics, machine learning, data engineering, API development and business intelligence for aerospace predictive maintenance.

This project is an educational prototype and is not validated for operational aircraft safety decisions.

## Author

Nithyasri

B.Sc. Data Science
