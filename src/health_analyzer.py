
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

class HealthAnalyzer:

    def __init__(self, df):
        self.df = df.copy()

    def descriptive_stats(self):
        columns = [
            "age",
            "weight",
            "height",
            "systolic_bp",
            "cholesterol"
        ]

        return self.df[columns].agg(
            ["mean", "median", "min", "max"]
        ).T

    def disease_rate(self):
        return self.df["disease"].mean()


    def plot_bp_vs_age(self):
        fig, ax = plt.subplots(figsize=(8, 5))

        ax.scatter(
            self.df["age"],
            self.df["systolic_bp"],
            alpha=0.4
        )

        ax.set_title("Age vs Systolic Blood Pressure")
        ax.set_xlabel("Age (years)")
        ax.set_ylabel("Systolic Blood Pressure (mmHg)")

        return ax


    def simple_regression(self):
        X = self.df[["age"]]
        y = self.df["systolic_bp"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = LinearRegression()
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        results = {
            "Intercept": model.intercept_,
            "Age Coefficient": model.coef_[0],
            "R²": r2_score(y_test, y_pred),
            "MAE": mean_absolute_error(y_test, y_pred)
        }

        return results

    
    def multiple_regression(self):
        features = ["age", "weight", "cholesterol"]

        X = self.df[features]
        y = self.df["systolic_bp"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = LinearRegression()
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        results = {
            "Intercept": model.intercept_,
            "Age Coefficient": model.coef_[0],
            "Weight Coefficient": model.coef_[1],
            "Cholesterol Coefficient": model.coef_[2],
            "R²": r2_score(y_test, y_pred),
            "MAE": mean_absolute_error(y_test, y_pred)
        }

        return results


