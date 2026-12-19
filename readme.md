# AI/ML Internship – Week 1: Data Analysis & Feature Engineering

**Student:** Hamid Raza  
**Roll Number:** 24AI61  
**Program:** BS Artificial Intelligence  
**Semester:** 5th Semester  
**University:** QUEST Nawabshah  
**Week:** 01  
**Focus:** Data Analysis, Data Quality, Statistical Analysis, Visualization & Feature Engineering

---

## Project Overview

This project is part of my AI/ML internship Week 1 work. It focuses on developing a complete data analysis and preprocessing workflow using the **Student Performance Dataset**.

The main objective is to understand the dataset, identify data quality issues, perform exploratory data analysis, apply statistical techniques, engineer meaningful features, and prepare leakage-safe datasets for machine learning.

## Objectives

- Perform Advanced Exploratory Data Analysis (EDA).
- Build a reusable data profiling function.
- Analyze missing values, duplicates, outliers, skewness and kurtosis.
- Implement reusable data cleaning and imputation techniques.
- Perform statistical hypothesis testing.
- Create meaningful visualizations and interactive charts.
- Engineer new features from existing student information.
- Build separate preprocessing pipelines.
- Prevent data leakage using train/test separation.
- Compare machine learning baselines using cross-validation.

## Dataset

**Dataset:** Student Performance Dataset  
**File:** `student-mat.csv`  
**Source:** UCI Student Performance Dataset

The dataset contains information about students, including:

- Demographic information
- Family background
- Study time and absences
- Social activities
- Previous academic grades
- Final grade (`G3`)

**Original dataset dimensions:** 395 rows × 33 columns.

## Tasks Completed

### Task 01 – Advanced Exploratory Data Analysis

- Loaded and explored the Student Performance Dataset.
- Configured Pandas display settings.
- Created a reusable `profile(df)` function.
- Classified columns as numeric, binary, nominal or ordinal.
- Analyzed unique values and missing percentages.
- Calculated skewness and kurtosis.
- Explored distributions and relationships between variables.
- Investigated academic performance patterns.

### Task 02 – Data Quality & Reusable Cleaning Function

Developed a reusable `clean_data(df)` function in `cleaning.py`.

Implemented:

- Duplicate detection and removal.
- Range validation for academic grades and demographic variables.
- Missing-value handling.
- Median imputation for numerical columns.
- Mode imputation for categorical columns.
- Data validation after cleaning.
- Exported the cleaned dataset.

**Output:** `student_clean.csv`

### Task 03 – Data Visualization & Statistical Analysis

Performed statistical analysis to understand factors associated with student performance.

Key analyses:

- Descriptive statistics.
- Correlation analysis.
- Distribution analysis.
- Heatmap and pairplot visualizations.
- Interactive G2 vs G3 visualization using Plotly.
- Pass/Fail classification (`G3 >= 10`).
- Independent statistical tests and hypothesis testing.

**Important findings:**

| Analysis | Result |
|---|---|
| Total students | 395 |
| Passed students | 265 (67.09%) |
| Failed students | 130 (32.91%) |
| Mean final grade (G3) | 10.415 |
| Median final grade (G3) | 11 |
| G2 and G3 correlation | 0.905 |
| G1 and G3 correlation | 0.801 |

Statistical tests included:

- Welch's t-test
- Mann–Whitney U test
- One-way ANOVA
- Chi-square test
- Pearson correlation

### Task 04 – Feature Engineering & Leakage-Safe Preprocessing

Created six engineered features:

1. `avg_alcohol`
2. `parent_edu`
3. `support_count`
4. `grade_trend`
5. `absences_bin`
6. `social_index`

Implemented a Scikit-learn `ColumnTransformer` with:

- StandardScaler for numerical features.
- OneHotEncoder for binary and nominal features.
- OrdinalEncoder for ordinal features.

Created two feature sets:

**Set A – Grade-Inclusive Model**
- Includes G1 and G2.
- Includes grade trend.
- Suitable when previous academic grades are available at prediction time.

**Set B – Early Prediction Model**
- Excludes G1, G2 and grade trend.
- Uses other student information for earlier prediction.

### Train/Test Split

- Training data: 80%
- Testing data: 20%
- Random state: 42
- Stratified splitting.
- Same train/test indices for both feature sets.
- Preprocessing fitted only on training data.

### Cross-Validation Results

5-Fold Stratified Cross-Validation:

| Feature Set | Model | Accuracy | F1 Score |
|---|---|---:|---:|
| Set A | Dummy Classifier | 0.6709 | 0.8030 |
| Set A | Logistic Regression | 0.9114 | 0.9341 |
| Set B | Dummy Classifier | 0.6709 | 0.8030 |
| Set B | Logistic Regression | 0.6901 | 0.7853 |

**Observation:** Set A achieved stronger results because previous academic grades are highly correlated with final performance. Set B represents an earlier prediction scenario and does not rely on those grades.

These are cross-validation results, not final independent test-set performance.

## Project Structure

```text
AI-ML_Internship_hamidraza6/
│
├── readme.md
│
└── Week1_Data_Analysis/
    │
    ├── data/
    │   ├── student-mat.csv
    │   ├── student_clean.csv
    │   └── interactive_g2_g3.html
    │
    ├── notebooks/
    │   ├── Day_1.ipynb
    │   ├── Task01_Advanced_EDA.ipynb
    │   ├── Task02_Data_Quality.ipynb
    │   ├── Task03_Visualization_Stats.ipynb
    │   ├── Task04_Feature_Pipeline.ipynb
    │   └── cleaning.py
    │
    └── outputs/
        ├── feature_names_set_A.txt
        ├── feature_names_set_B.txt
        ├── preprocessor_set_A.joblib
        ├── preprocessor_set_B.joblib
        ├── processed_test_set_A.csv
        ├── processed_test_set_B.csv
        ├── processed_train_set_A.csv
        └── processed_train_set_B.csv
```

*Note: The structure shows the expected raw dataset location; add `student-mat.csv` if it is not already present in the repository.*

## Technologies & Libraries

- Python 3.10
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- SciPy
- Scikit-learn
- Joblib
- Git & GitHub
- VS Code

## Environment Setup

Clone the repository:

```bash
git clone https://github.com/hamidraza6/AI-ML_Internship_hamidraza6.git
```

Navigate to the project:

```bash
cd AI-ML_Internship_hamidraza6
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn plotly scipy scikit-learn joblib jupyter ipykernel
```

Start Jupyter:

```bash
jupyter notebook
```

## Key Learning Outcomes

Through this week's work, I practiced:

- Understanding real-world datasets.
- Writing reusable Python functions.
- Performing advanced EDA.
- Identifying and handling data quality issues.
- Applying statistical hypothesis testing.
- Interpreting statistical results.
- Creating meaningful data visualizations.
- Performing feature engineering.
- Building Scikit-learn preprocessing pipelines.
- Avoiding data leakage.
- Evaluating models using stratified cross-validation.
- Organizing reproducible data science projects.

## Week 1 Progress

- [x] Task 01 – Advanced EDA
- [x] Task 02 – Data Quality & Cleaning
- [x] Task 03 – Visualization & Statistical Analysis
- [x] Task 04 – Feature Engineering & Preprocessing

## Author

**Hamid Raza**  
BS Artificial Intelligence – 5th Semester  
QUEST Nawabshah

**GitHub:** https://github.com/hamidraza6

---

*This repository documents my practical learning journey in Data Science and Artificial Intelligence, with a focus on building industry-oriented skills through hands-on projects.*