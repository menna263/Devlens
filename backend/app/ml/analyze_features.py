
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATASET_PATH = BASE_DIR / "data" / "processed" / "combined_dataset.csv"

def analyze_features():
    df = pd.read_csv(DATASET_PATH)

    features = ["LOC", "CC", "MaxCC", "NPM", "NOC", "Imports"]

    print("\n========== FEATURE PERCENTILES ==========")
    print(df[features].quantile([0.50, 0.75, 0.90, 0.95, 0.99]).to_string())

    print("\n========== FEATURE SKEWNESS ==========")
    print(df[features].skew().round(2).to_string())

    print("\n========== CORRELATION WITH LABEL ==========")
    print(
        df[features + ["Label"]]
        .corr()["Label"]
        .sort_values(ascending=False)
        .round(3)
    )

if __name__ == "__main__":
    analyze_features()
