
# DevLens - Dataset Documentation

## 1. Dataset Source

Dataset: PyDefectData

Source: https://github.com/kapserahul74/PyDefectData

Purpose: Software defect prediction using source-code metrics.

## 2. Dataset Overview

- Total records: 3,775
- Projects: 5
- Features: 6
- Target column: Label

Projects:
- Scrapy
- Redash
- Pandas
- NumPy
- JAX

## 3. Features

| Feature | Description |
|---|---|
| LOC | Lines of Code |
| CC | Cyclomatic Complexity |
| MaxCC | Maximum Cyclomatic Complexity |
| NPM | Number of Public Methods |
| NOC | Number of Children |
| Imports | Import-related metric (exact definition to verify) |
| Label | Defect classification |

## 4. Target Labels

- 0: Non-defective file
- 1: Defective file

## 5. Dataset Quality

- Missing values: 0
- Duplicate rows: 0
- Duplicate project/file pairs: 0
- Label 0: 2,803
- Label 1: 972

## 6. Known Limitations

- The dataset is imbalanced.
- Feature distributions are strongly right-skewed.
- Some metric definitions require further verification.
- The dataset contains only five projects.
- Defect prediction does not represent every possible type of code risk.

## 7. Validation Strategy

DevLens will use project-based validation to investigate
whether the model can predict defects in projects it
has not encountered during training.

## 8. Attribution

The original dataset is credited to its PyDefectData
repository and authors. Consult the original repository
for its license and citation requirements before redistribution.
