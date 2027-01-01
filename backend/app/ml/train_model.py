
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
    roc_auc_score,
    classification_report,
    confusion_matrix
)


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = BASE_DIR / "data" / "processed" / "combined_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

FEATURES = ["LOC", "CC", "MaxCC", "NPM", "NOC", "Imports"]
TARGET = "Label"


# Logarithmic transformation
def log_transform(values):
    return np.log1p(values)


# Create the complete ML pipeline
def create_model():

    model = Pipeline([
        (
            "log_transform",
            FunctionTransformer(
                func=log_transform,
                validate=False
            )
        ),
        (
            "scaler",
            StandardScaler()
        ),
        (
            "classifier",
            LogisticRegression(
                class_weight="balanced",
                max_iter=2000,
                random_state=42
            )
        )
    ])

    return model


def train_model():

    # Load dataset
    df = pd.read_csv(DATASET_PATH)

    X = df[FEATURES]
    y = df[TARGET]
    groups = df["Project"]

    # Leave one entire project out for testing
    logo = LeaveOneGroupOut()

    all_predictions = np.zeros(len(df), dtype=int)
    all_probabilities = np.zeros(len(df), dtype=float)

    print("\n========== PROJECT-BASED MODEL EVALUATION ==========")

    for train_index, test_index in logo.split(X, y, groups):

        X_train = X.iloc[train_index]
        X_test = X.iloc[test_index]

        y_train = y.iloc[train_index]
        y_test = y.iloc[test_index]

        test_project = groups.iloc[test_index].iloc[0]

        # Create a fresh pipeline for each round
        model = create_model()

        # Train
        model.fit(X_train, y_train)

        # Predict
        predictions = model.predict(X_test)
        probabilities = model.predict_proba(X_test)[:, 1]

        all_predictions[test_index] = predictions
        all_probabilities[test_index] = probabilities

        print(f"\n========== TEST PROJECT: {test_project.upper()} ==========")

        print("Training records:", len(train_index))
        print("Testing records:", len(test_index))

        print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
        print(
            "Balanced accuracy:",
            round(balanced_accuracy_score(y_test, predictions), 4)
        )

        print(
            "Precision:",
            round(precision_score(y_test, predictions, zero_division=0), 4)
        )

        print(
            "Recall:",
            round(recall_score(y_test, predictions, zero_division=0), 4)
        )

        print(
            "F1-score:",
            round(f1_score(y_test, predictions, zero_division=0), 4)
        )

        if y_test.nunique() == 2:
            print(
                "ROC-AUC:",
                round(roc_auc_score(y_test, probabilities), 4)
            )

        print("\nClassification report:")
        print(classification_report(y_test, predictions, zero_division=0))

        print("Confusion matrix:")
        print(confusion_matrix(y_test, predictions))

    # Overall out-of-project evaluation
    print("\n========== OVERALL EVALUATION ==========")

    print("Accuracy:", accuracy_score(y, all_predictions))

    print(
        "Balanced accuracy:",
        balanced_accuracy_score(y, all_predictions)
    )

    print(
        "Precision:",
        precision_score(y, all_predictions, zero_division=0)
    )

    print(
        "Recall:",
        recall_score(y, all_predictions, zero_division=0)
    )

    print(
        "F1-score:",
        f1_score(y, all_predictions, zero_division=0)
    )

    print(
        "ROC-AUC:",
        roc_auc_score(y, all_probabilities)
    )

    print("\nOverall classification report:")
    print(classification_report(y, all_predictions, zero_division=0))

    print("Overall confusion matrix:")
    print(confusion_matrix(y, all_predictions))

    # Save predictions from the held-out projects
    results = df[["File", "Project", TARGET]].copy()

    results["Predicted_Label"] = all_predictions
    results["Defect_Probability"] = all_probabilities

    results_path = OUTPUT_DIR / "model_evaluation_predictions.csv"
    results.to_csv(results_path, index=False)

    # Train final model on all available records for future inference.
    # Evaluation above remains based on held-out projects.
    final_model = create_model()
    final_model.fit(X, y)

    model_path = OUTPUT_DIR / "devlens_model.joblib"
    joblib.dump(final_model, model_path)

    print("\n========== MODEL SAVED ==========")
    print("Model:", model_path)
    print("Evaluation predictions:", results_path)


if __name__ == "__main__":
    train_model()
