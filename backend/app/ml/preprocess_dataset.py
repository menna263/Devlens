
import pandas as pd
import joblib

from pathlib import Path
from sklearn.preprocessing import StandardScaler, FunctionTransformer
from sklearn.pipeline import Pipeline
import numpy as np


BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = BASE_DIR / "data" / "processed" / "combined_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

FEATURES = ["LOC", "CC", "MaxCC", "NPM", "NOC", "Imports"]
TARGET = "Label"


def log_transform(values):
    return np.log1p(values)


def preprocess_dataset():

    df = pd.read_csv(DATASET_PATH)

    X = df[FEATURES]
    y = df[TARGET]

    preprocessing_pipeline = Pipeline([
        ("log_transform", FunctionTransformer(
            func=log_transform,
            validate=False
        )),
        ("scaler", StandardScaler())
    ])

    X_processed = preprocessing_pipeline.fit_transform(X)

    processed_df = pd.DataFrame(
        X_processed,
        columns=FEATURES
    )

    processed_df[TARGET] = y.values
    processed_df["Project"] = df["Project"].values
    processed_df["File"] = df["File"].values

    output_path = OUTPUT_DIR / "preprocessed_dataset.csv"
    processed_df.to_csv(output_path, index=False)

    pipeline_path = OUTPUT_DIR / "preprocessing_pipeline.joblib"
    joblib.dump(preprocessing_pipeline, pipeline_path)

    print("\n========== PREPROCESSING COMPLETE ==========")
    print("Original dataset shape:", df.shape)
    print("Processed dataset shape:", processed_df.shape)

    print("\nFeature means:")
    print(processed_df[FEATURES].mean().round(3))

    print("\nFeature standard deviations:")
    print(processed_df[FEATURES].std().round(3))

    print("\nSaved dataset:", output_path)
    print("Saved pipeline:", pipeline_path)


if __name__ == "__main__":
    preprocess_dataset()

