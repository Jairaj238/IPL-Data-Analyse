import sys, os, textwrap, math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.figsize"] = (10, 5)
plt.rcParams["axes.grid"] = True

os.makedirs("out", exist_ok=True)

def safe_div(n, d):
    return float(n) / float(d) if d not in [0, 0.0, None, np.nan] else np.nan

def show_head(df, n=5, title=None):
    if title:
        print(f"\n=== {title} (top {n}) ===")
    print(df.head(n))

def plot_bar(series_or_df, title="", xlabel="", ylabel="Count", rotation=45):
    """
    Accepts a pd.Series (index = labels, values = heights) or a 2-col df.
    One chart per call; uses matplotlib; no custom colors.
    """
    plt.figure()
    if isinstance(series_or_df, pd.Series):
        data = series_or_df
    else:
        if series_or_df.shape[1] < 2:
            raise ValueError("DataFrame needs at least 2 columns to plot.")
        data = series_or_df.set_index(series_or_df.columns[0])[series_or_df.columns[1]]
    data.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=rotation)
    plt.tight_layout()
    plt.show()

print("Environment ready.")

matches_path = "matches.csv"
deliveries_path = "deliveries.csv"

if not os.path.exists(matches_path) or not os.path.exists(deliveries_path):
    raise FileNotFoundError("Please make sure matches.csv and deliveries.csv are in the project folder.")

matches = pd.read_csv(matches_path, parse_dates=["date"], low_memory=False)
deliveries = pd.read_csv(deliveries_path, low_memory=False)

def strip_str_cols(df):
    for c in df.select_dtypes(include=["object"]).columns:
        df[c] = df[c].astype(str).str.strip()
    return df

matches = strip_str_cols(matches)
deliveries = strip_str_cols(deliveries)

print("\n Files loaded:")
print(f"- matches: {matches.shape} rows, {matches.columns.tolist()}")
print(f"- deliveries: {deliveries.shape} rows, {deliveries.columns.tolist()}")

show_head(matches, 5, "Matches")
show_head(deliveries, 5, "Deliveries")

print("\n🔎 Null checks (percent null per column):")
nulls_matches = (matches.isna().mean()*100).round(2).sort_values(ascending=False)
nulls_deliveries = (deliveries.isna().mean()*100).round(2).sort_values(ascending=False)
print(pd.DataFrame({"matches_null_%": nulls_matches}))
print(pd.DataFrame({"deliveries_null_%": nulls_deliveries}))

matches.to_csv("out/matches_clean.csv", index=False)
deliveries.to_csv("out/deliveries_clean.csv", index=False)
print("💾 Saved basic-clean CSVs to /out")

matches.to_csv("cleaned_matches.csv", index=False)
deliveries.to_csv("cleaned_deliveries.csv", index=False)
print("\n🎉 Done! Cleaned files saved as cleaned_matches.csv and cleaned_deliveries.csv in project folder.")
