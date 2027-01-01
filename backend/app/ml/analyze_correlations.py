import pandas as pd
import numpy as np

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    BASE_DIR / "data" / "processed" / "combined_dataset.csv"
)

FEATURES = ["LOC", "CC", "MaxCC", "NPM", "NOC", "Imports"]


def analyze_correlations():

    df = pd.read_csv(DATASET_PATH)

    # Apply the same log transformation used during training
    X = np.log1p(df[FEATURES])

    correlation_matrix = X.corr()

    print("\n========== FEATURE CORRELATION MATRIX ==========")
    print(correlation_matrix.round(3))

    print("\n========== STRONG FEATURE RELATIONSHIPS ==========")

    for i in range(len(FEATURES)):
        for j in range(i + 1, len(FEATURES)):

            feature_a = FEATURES[i]
            feature_b = FEATURES[j]

            correlation = correlation_matrix.loc[
                feature_a, feature_b
            ]

            if abs(correlation) >= 0.7:
                print(
                    f"{feature_a} and {feature_b}: "
                    f"{correlation:.3f}"
                )


if __name__ == "__main__":
    analyze_correlations()