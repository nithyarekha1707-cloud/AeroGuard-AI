from fastapi import FastAPI, HTTPException
from pathlib import Path
import pandas as pd
import json

app = FastAPI(
    title="AeroGuard AI API",
    description="Aerospace Surveillance Analysis and Predictive Maintenance API",
    version="1.0.0"
)

OUTPUTS = Path(__file__).resolve().parent / "outputs"


def load_data(filename):
    path = OUTPUTS / filename

    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"{filename} not found"
        )

    df = pd.read_csv(path)
    return json.loads(df.to_json(orient="records"))


@app.get("/")
def home():
    return {
        "project": "AeroGuard AI",
        "message": "Welcome to AeroGuard AI API",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {"status": "running"}


@app.get("/engines")
def engine_predictions():
    return load_data("engine_predictions.csv")


@app.get("/fleet-health")
def fleet_health():
    return load_data("dbt_fleet_health.csv")


@app.get("/maintenance-risk")
def maintenance_risk():
    return load_data("sql_risk_summary.csv")


@app.get("/surveillance")
def surveillance():
    return load_data("dbt_surveillance_summary.csv")