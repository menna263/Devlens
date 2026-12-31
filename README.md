## Machine Learning – Code Defect Prediction

DevLens includes a machine learning component designed to predict potential software defects at the file level using software code metrics.

The initial model is trained using publicly available software defect datasets from five Python projects: Scrapy, Redash, Pandas, NumPy, and JAX.

### Dataset

- **Total records:** 3,775 source-code file records
- **Projects:** Scrapy, Redash, Pandas, NumPy, and JAX
- **Target variable:** Binary defect classification
  - `0` – Non-defective
  - `1` – Defective
- **Input features:** 
  - LOC – Lines of Code
  - CC – Cyclomatic Complexity
  - MaxCC – Maximum Cyclomatic Complexity
  - NPM – Number of Public Methods
  - NOC – Number of Children
  - Imports – Import count

### Machine Learning Pipeline

The initial ML workflow includes:

1. Dataset collection and preparation.
2. Exploratory data analysis and data quality checks.
3. Feature distribution and correlation analysis.
4. Logarithmic transformation using `log1p`.
5. Feature standardization using `StandardScaler`.
6. Logistic Regression model training.
7. Evaluation using Leave-One-Project-Out cross-validation.
8. Comparison of full-feature and reduced-feature models.

### Initial Model Results

The first Logistic Regression model was evaluated using project-based validation.

| Metric | Initial Model |
|---|---:|
| Accuracy | 67.18% |
| Balanced Accuracy | 69.33% |
| Precision | 42.15% |
| Recall | 73.77% |
| F1-score | 53.65% |
| ROC-AUC | 72.31% |

A second experiment using four selected features achieved an F1-score of 53.80%.

These results represent initial experiments on the selected public datasets and are not guarantees of performance on unseen repositories.

### Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib

### Current Development Status

The initial dataset preparation pipeline and Logistic Regression experiments have been completed. Further model experimentation, improvement, and integration with the DevLens repository analysis system are ongoing.

**Note:** The current model predicts historical software defect labels using file-level metrics. It is not yet a security vulnerability detector.
