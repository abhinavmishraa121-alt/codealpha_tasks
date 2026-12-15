"""CodeAlpha Task 3: Data Visualization.

Creates four charts from the restaurant tips dataset and saves
them in the charts folder.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = Path("data/tips.csv")
CHART_DIR = Path("charts")


def main():
    df = pd.read_csv(DATA_PATH)
    df["tip_percent"] = (df["tip"] / df["total_bill"] * 100).round(2)

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # Chart 1: relationship between total bill and tip.
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="total_bill", y="tip", hue="time")
    plt.title("Total Bill vs Tip")
    plt.xlabel("Total Bill")
    plt.ylabel("Tip")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "bill_vs_tip.png", dpi=200)
    plt.close()

    # Chart 2: average bill by day.
    plt.figure(figsize=(8, 5))
    day_order = ["Thur", "Fri", "Sat", "Sun"]
    sns.barplot(data=df, x="day", y="total_bill", order=day_order, estimator="mean")
    plt.title("Average Total Bill by Day")
    plt.xlabel("Day")
    plt.ylabel("Average Total Bill")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "average_bill_by_day.png", dpi=200)
    plt.close()

    # Chart 3: tip percentage distribution.
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="tip_percent", bins=20, kde=True)
    plt.title("Distribution of Tip Percentage")
    plt.xlabel("Tip Percentage")
    plt.ylabel("Number of Bills")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "tip_percent_distribution.png", dpi=200)
    plt.close()

    # Chart 4: tip percentage by smoker status.
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="smoker", y="tip_percent")
    plt.title("Tip Percentage: Smoker vs Non-Smoker")
    plt.xlabel("Smoker")
    plt.ylabel("Tip Percentage")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "tip_percent_by_smoker.png", dpi=200)
    plt.close()

    print(f"4 charts saved in {CHART_DIR}/")


if __name__ == "__main__":
    main()
