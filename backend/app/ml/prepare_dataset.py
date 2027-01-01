
import pandas as pd
from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Dataset directories
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Create processed directory
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# Dataset files
DATASETS = {
    "scrapy": "scrapy_file_level_dataset.csv",
    "redash": "redash_file_level_dataset.csv",
    "pandas": "pandas_file_level_dataset.csv",
    "numpy": "numpy_file_level_dataset.csv",
    "jax": "jax_file_level_dataset.csv",
}


EXPECTED_COLUMNS = [
    "File",
    "LOC",
    "CC",
    "MaxCC",
    "NPM",
    "NOC",
    "Imports",
    "Label",
]


def load_datasets():

    all_datasets = []

    for project, filename in DATASETS.items():

        file_path = RAW_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        print(f"Loading {project} dataset...")

        df = pd.read_csv(file_path)

        # Validate dataset columns
        missing_columns = [
            column for column in EXPECTED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"{filename} is missing columns: {missing_columns}"
            )

        # Keep the expected columns
        df = df[EXPECTED_COLUMNS].copy()

        # Identify the original project
        df["Project"] = project

        all_datasets.append(df)

        print(f"Loaded {len(df)} records.")

    return all_datasets


def prepare_dataset():

    datasets = load_datasets()

    # Combine all datasets
    combined_df = pd.concat(
        datasets,
        ignore_index=True
    )

    # Convert metric columns to numeric
    numeric_columns = [
        "LOC",
        "CC",
        "MaxCC",
        "NPM",
        "NOC",
        "Imports",
        "Label",
    ]

    for column in numeric_columns:
        combined_df[column] = pd.to_numeric(
            combined_df[column],
            errors="raise"
        )

    # Validate labels without assuming their meaning
    if not set(combined_df["Label"].unique()).issubset({0, 1}):
        raise ValueError("Unexpected label values found.")

    # Save combined dataset
    output_path = PROCESSED_DIR / "combined_dataset.csv"

    combined_df.to_csv(
        output_path,
        index=False
    )

    print("\nDataset preparation completed!")
    print("--------------------------------")
    print("Total records:", len(combined_df))
    print("Total columns:", len(combined_df.columns))

    print("\nRecords per project:")
    print(combined_df["Project"].value_counts())

    print("\nLabel distribution:")
    print(combined_df["Label"].value_counts())

    print("\nMissing values:")
    print(combined_df.isnull().sum())

    print("\nSaved to:", output_path)


if __name__ == "__main__":
    prepare_dataset()
