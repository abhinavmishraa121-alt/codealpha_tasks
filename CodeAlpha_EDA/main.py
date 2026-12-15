"""CodeAlpha Task 2: Exploratory Data Analysis (EDA).

Dataset: restaurant tips data (244 bills).
The script explores the data and saves a simple report in
output/eda_report.txt.
"""

from pathlib import Path

import pandas as pd

DATA_PATH = Path("data/tips.csv")
OUTPUT_PATH = Path("output/eda_report.txt")


def main():
    df = pd.read_csv(DATA_PATH)

    # A new column: tip as a percentage of the total bill.
    df["tip_percent"] = (df["tip"] / df["total_bill"] * 100).round(2)

    lines = []
    lines.append("EXPLORATORY DATA ANALYSIS - RESTAURANT TIPS")
    lines.append("=" * 48)
    lines.append(f"Rows: {df.shape[0]}")
    lines.append(f"Columns: {df.shape[1]}")
    lines.append("")
    lines.append("Columns and data types:")
    for column, dtype in df.dtypes.items():
        lines.append(f"- {column}: {dtype}")

    lines.append("")
    lines.append("Missing values:")
    for column, count in df.isna().sum().items():
        lines.append(f"- {column}: {count}")

    lines.append("")
    lines.append("Summary statistics:")
    lines.append(df.describe(include="all").round(2).to_string())

    lines.append("")
    lines.append("Average total bill by day:")
    lines.append(df.groupby("day", observed=True)["total_bill"].mean().round(2).to_string())

    lines.append("")
    lines.append("Average tip percentage by time:")
    lines.append(df.groupby("time", observed=True)["tip_percent"].mean().round(2).to_string())

    lines.append("")
    lines.append("Average tip percentage by smoker status:")
    lines.append(df.groupby("smoker", observed=True)["tip_percent"].mean().round(2).to_string())

    correlation = df["total_bill"].corr(df["tip"])
    lines.append("")
    lines.append(f"Correlation between total bill and tip: {correlation:.2f}")

    lines.append("")
    lines.append("Key findings:")
    lines.append("- Higher total bills generally receive higher tips.")
    lines.append("- Dinner bills are usually larger than lunch bills.")
    lines.append("- Weekend days contribute a large share of the records.")
    lines.append("- Tip percentage is more useful than tip amount for fair comparison.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print("\n".join(lines))
    print(f"\nReport saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
