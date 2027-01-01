import joblib
import pandas as pd
import numpy as np
from pathlib import Path

def log_transform(values):
    return np.log1p(values)

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    BASE_DIR / "data" / "processed" / "devlens_model.joblib"
)

FEATURES = ["LOC", "CC", "MaxCC", "NPM", "NOC", "Imports"]


def analyze_model():

    model = joblib.load(MODEL_PATH)

    classifier = model.named_steps["classifier"]

    coefficients = classifier.coef_[0]

    results = pd.DataFrame({
        "Feature": FEATURES,
        "Coefficient": coefficients
    })

    results["Absolute_Importance"] = (
        results["Coefficient"].abs()
    )

    results = results.sort_values(
        by="Absolute_Importance",
        ascending=False
    )

    print("\n========== MODEL FEATURE ANALYSIS ==========")

    print(results.to_string(index=False))

    print("\n========== INTERPRETATION ==========")

    for _, row in results.iterrows():

        direction = (
            "increases"
            if row["Coefficient"] > 0
            else "decreases"
        )

        print(
            f"{row['Feature']}: "
            f"{direction} the model's predicted defect tendency."
        )


if __name__ == "__main__":
    analyze_model()