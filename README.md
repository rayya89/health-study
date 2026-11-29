# Health Study – Statistical Analysis

## Project Overview

This project is an individual Data Science assignment that analyzes health data from 800 participants using Python.

The dataset includes age, sex, height, weight, systolic blood pressure, cholesterol, smoking status, and disease status.

The project consists of two parts:

- **Del 1 (`del1` branch):** Descriptive statistics, data visualization, disease simulation, confidence intervals, hypothesis testing, and statistical power analysis.
- **Del 2 (`del2` branch):** Code refactoring using functions, modules, and object-oriented programming, together with extended visualization and linear regression analysis.

The `del2` branch builds on the work completed in Del 1.

## Del 1 – Analysis

The notebook includes:

- Data exploration and quality checks
- Descriptive statistics and data visualization
- Disease occurrence simulation
- 95% confidence intervals using normal approximation and bootstrap
- Hypothesis testing using a one-sided Welch's t-test
- Statistical power simulation and effect size comparison

## Del 2 – Extended Analysis and Pipeline

Del 2 extends the previous analysis by organizing reusable code into modules and classes.

### Code Structure

- `src/io_utils.py` contains a reusable function for loading the dataset.
- `src/health_analyzer.py` contains the `HealthAnalyzer` class.
- The class provides methods for descriptive statistics, disease prevalence, visualization, and regression analysis.
- Functions and methods include docstrings.

### Extended Analysis

- Scatter plot of age versus systolic blood pressure
- Simple linear regression using age
- Multiple linear regression using age, weight, and cholesterol
- Model evaluation using R² and Mean Absolute Error (MAE)
- Comparison of the two regression models

### Main Findings

The simple regression model achieved an R² of 0.395 and an MAE of 7.748 mmHg.

The multiple regression model achieved an R² of 0.422 and an MAE of 7.639 mmHg.

The multiple regression model showed a small improvement in predictive performance on the test dataset.

Methodological choices, interpretations, limitations, and references are documented in the notebook.

## Technologies

- Python 3.12.10
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- scikit-learn
- Jupyter Notebook

## Project Structure

```text
health-study/
├── data/
│   └── health_study_dataset.csv
├── notebooks/
│   └── health_study_analysis.ipynb
├── src/
│   ├── __init__.py
│   ├── io_utils.py
│   └── health_analyzer.py
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run

### 1. Clone the repository

```powershell
git clone -b del2 https://github.com/rayya89/health-study.git
cd health-study
```

### 2. Create a virtual environment

Use Python 3.12:

```powershell
py -3.12 -m venv .venv
```

### 3. Install the required libraries

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Run the notebook

1. Open `notebooks/health_study_analysis.ipynb` in VS Code.
2. Select the Python kernel from `.venv`.
3. Run all cells from top to bottom.

The notebook uses relative file paths to support execution from both the project root and the `notebooks` directory.

## Reproducibility

Fixed random seeds are used for simulations and bootstrap calculations to make the results reproducible.

A fixed random state is also used for the regression train/test splits to ensure consistent model comparisons.

The notebook was tested successfully using **Restart & Run All** in VS Code.

## References

Documentation and sources supporting the statistical methods are provided in the notebook.
