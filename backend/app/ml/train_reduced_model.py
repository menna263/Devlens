import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import LeaveOneGroupOut

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = BASE_DIR / "data" / "processed" / "combined_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Reduced feature set
FEATURES = ["LOC", "CC", "NOC", "Imports"]

TARGET = "Label"


def log_transform(values):
    return np.log1p(values)


def create_model():

    return Pipeline([
        ("log_transform", FunctionTransformer(
            func=log_transform,
            validate=False
        )),

        ("scaler", StandardScaler()),

        ("classifier", LogisticRegression(
            class_weight="balanced",
            max_iter=2000,
            random_state=42
        ))
    ])


def train_model():

    df = pd.read_csv(DATASET_PATH)

    X = df[FEATURES]
    y = df[TARGET]
    groups = df["Project"]

    logo = LeaveOneGroupOut()

    all_predictions = np.zeros(len(df), dtype=int)
    all_probabilities = np.zeros(len(df), dtype=float)

    print("\n========== REDUCED MODEL EVALUATION ==========")

    for train_index, test_index in logo.split(X, y, groups):

        X_train = X.iloc[train_index]
        X_test = X.iloc[test_index]

        y_train = y.iloc[train_index]
        y_test = y.iloc[test_index]

        test_project = groups.iloc[test_index].iloc[0]

        model = create_model()

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)
        probabilities = model.predict_proba(X_test)[:, 1]

        all_predictions[test_index] = predictions
        all_probabilities[test_index] = probabilities

        print(f"\nTEST PROJECT: {test_project.upper()}")

        print("Accuracy:", round(
            accuracy_score(y_test, predictions), 4
        ))

        print("Balanced accuracy:", round(
            balanced_accuracy_score(y_test, predictions), 4
        ))

        print("Precision:", round(
            precision_score(y_test, predictions, zero_division=0), 4
        ))

        print("Recall:", round(
            recall_score(y_test, predictions, zero_division=0), 4
        ))

        print("F1-score:", round(
            f1_score(y_test, predictions, zero_division=0), 4
        ))

        print("ROC-AUC:", round(
            roc_auc_score(y_test, probabilities), 4
        ))

    print("\n========== OVERALL REDUCED MODEL ==========")

    print("Accuracy:", round(
        accuracy_score(y, all_predictions), 4
    ))

    print("Balanced accuracy:", round(
        balanced_accuracy_score(y, all_predictions), 4
    ))

    print("Precision:", round(
        precision_score(y, all_predictions, zero_division=0), 4
    ))

    print("Recall:", round(
        recall_score(y, all_predictions, zero_division=0), 4
    ))

    print("F1-score:", round(
        f1_score(y, all_predictions, zero_division=0), 4
    ))

    print("ROC-AUC:", round(
        roc_auc_score(y, all_probabilities), 4
    ))

    # Train final reduced model on all records
    final_model = create_model()
    final_model.fit(X, y)

    model_path = OUTPUT_DIR / "devlens_reduced_model.joblib"

    joblib.dump(final_model, model_path)

    print("\nReduced model saved:", model_path)


if __name__ == "__main__":
    train_model()