
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    BASE_DIR / "data" / "processed" / "combined_dataset.csv"
)


def inspect_dataset():

    df = pd.read_csv(DATASET_PATH)

    print("\n========== DATASET OVERVIEW ==========")

    print("Shape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\n========== LABEL DISTRIBUTION ==========")

    print(df["Label"].value_counts())

    print("\nLabel percentages:")
    print(
        df["Label"].value_counts(normalize=True) * 100
    )

    print("\n========== PROJECT DISTRIBUTION ==========")

    print(df["Project"].value_counts())

    print("\nLabels by project:")
    print(
        pd.crosstab(df["Project"], df["Label"])
    )

    print("\n========== FEATURE STATISTICS ==========")

    numeric_columns = [
        "LOC",
        "CC",
        "MaxCC",
        "NPM",
        "NOC",
        "Imports"
    ]

    print(df[numeric_columns].describe())

    print("\n========== DATA QUALITY ==========")

    print("Missing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    print("\nDuplicate file/project pairs:")
    print(
        df.duplicated(
            subset=["Project", "File"]
        ).sum()
    )


if __name__ == "__main__":
    inspect_dataset()
