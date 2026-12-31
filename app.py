from pathlib import Path

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns


# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Input and output paths
CSV_PATH = BASE_DIR / "sales.csv"
OUTPUT_DIR = BASE_DIR / "output"


def main():

    # Check whether CSV exists
    if not CSV_PATH.exists():
        print("Error: sales.csv not found.")
        print("Place sales.csv in the same folder as app.py")
        return

    # 1. Load Dataset
    try:
        df = pd.read_csv(CSV_PATH)
    except (OSError, ValueError) as error:
        print("Error loading CSV:", error)
        return

    print("\nOriginal Dataset")
    print(df)

    # Validate required columns
    required_columns = {"product", "category", "units", "price"}

    if not required_columns.issubset(df.columns):
        print("Error: CSV must contain product, category, units, price")
        return

    print("\nDataset Information")
    df.info()

    print("\nMissing Values")
    print(df.isna().sum())

    original_rows = len(df)

    # 2. Data Cleaning

    # Remove extra spaces
    df["product"] = df["product"].astype("string").str.strip()
    df["category"] = df["category"].astype("string").str.strip()

    # Handle missing categories
    df["category"] = df["category"].fillna("Unknown")
    df["category"] = df["category"].replace("", "Unknown")

    # Convert columns to numeric values
    df["units"] = pd.to_numeric(df["units"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Replace infinite values
    df = df.replace([np.inf, -np.inf], np.nan)

    # Remove missing required values
    df = df.dropna(subset=["product", "units", "price"])

    # Remove empty product names
    df = df[df["product"] != ""]

    # Remove invalid sales values
    df = df[(df["units"] > 0) & (df["price"] >= 0)]

    # Remove identical rows
    df = df.drop_duplicates().copy()

    if df.empty:
        print("Error: No valid rows remain after cleaning.")
        return

    print("\nCleaned Dataset")
    print(df)

    # 3. Data Analysis

    df["revenue"] = df["units"] * df["price"]

    total_revenue = df["revenue"].sum()
    average_revenue = df["revenue"].mean()

    print("\nTotal Revenue")
    print(f"Rs. {total_revenue:,.2f}")

    print("\nAverage Revenue")
    print(f"Rs. {average_revenue:,.2f}")

    # Category-wise analysis
    summary = (
        df.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
    )

    print("\nCategory-wise Revenue")
    print(summary)

    # 4. Create Output Folder
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Save cleaned dataset
    df.to_csv(
        OUTPUT_DIR / "cleaned_sales.csv",
        index=False
    )

    # Save summary
    summary.to_csv(
        OUTPUT_DIR / "category_summary.csv",
        index=False
    )

    # 5. Generate Chart
    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=summary,
        x="category",
        y="revenue",
        ax=ax
    )

    ax.set_title("Revenue by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Revenue (INR)")

    fig.tight_layout()

    fig.savefig(OUTPUT_DIR / "revenue.png")
    plt.close(fig)

    # 6. Generate HTML Report
    table = summary.to_html(index=False)

    report = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Sales Analysis Report</title>
    </head>
    <body>
        <h1>Python Sales Analysis Report</h1>

        <h2>Summary</h2>
        <p>Original Rows: {original_rows}</p>
        <p>Cleaned Rows: {len(df)}</p>
        <p>Removed Rows: {original_rows - len(df)}</p>
        <p>Total Revenue: Rs. {total_revenue:,.2f}</p>
        <p>Average Revenue: Rs. {average_revenue:,.2f}</p>

        <h2>Category-wise Revenue</h2>
        {table}

        <h2>Revenue Chart</h2>
        <img src="revenue.png" alt="Revenue chart" width="600">
    </body>
    </html>
    """

    report_path = OUTPUT_DIR / "report.html"

    report_path.write_text(report, encoding="utf-8")

    print("\nAnalysis completed successfully!")
    print(f"Report saved to: {report_path}")


if __name__ == "__main__":
    main()