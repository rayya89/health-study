
import pandas as pd
import matplotlib.pyplot as plt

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
