"""
Lab 3 (DS-Lab-13-EDA): Exploratory Data Analysis of Mexico Housing Data
========================================================================

This is the VS Code version of the Colab notebook. It does the same
analysis, but instead of showing charts in notebook cells it:
  1. prints the results in the terminal, and
  2. saves every chart as a PNG image in the "charts" folder
     (so the images can be used in the project report).

How to run:
    pip install pandas matplotlib
    python main.py
"""

import os

import matplotlib.pyplot as plt
import pandas as pd

# ----------------------------------------------------------------------
# 1. Load the dataset
# ----------------------------------------------------------------------
# The dataset is the cleaned Mexico real-estate file used in Lab 3
# (1,736 listings). A local copy is included in the "data" folder.
# NOTE: the original Colab notebook loaded this file from a GitHub
# link, but that link no longer works (404 error), so this project
# uses the included local copy and runs without internet.
LOCAL_DATA = os.path.join("data", "mexico-real-estate-clean.csv")

if not os.path.exists(LOCAL_DATA):
    raise FileNotFoundError(
        "Dataset not found: " + LOCAL_DATA + "\n"
        "Make sure you opened the whole project folder in VS Code "
        "and run main.py from inside that folder."
    )

df = pd.read_csv(LOCAL_DATA)
print("Dataset loaded from local file:", LOCAL_DATA)

# Print object type, shape, and first 5 rows
print("\ndf type:", type(df))
print("df shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# Make sure the charts folder exists
os.makedirs("charts", exist_ok=True)

# ----------------------------------------------------------------------
# 2. Top 10 states by number of listings
# ----------------------------------------------------------------------
top10_states = df["state"].value_counts().head(10)
print("\nTop 10 states by number of listings:")
print(top10_states)

# Pie chart of the top 10 states
plt.figure(figsize=(10, 7))
plt.pie(top10_states, labels=top10_states.index)
plt.title("Top 10 States by Number of Listings")
plt.tight_layout()
plt.savefig(os.path.join("charts", "01_top10_states_pie.png"), dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 3. Summary statistics of area and price
# ----------------------------------------------------------------------
summary = df[["area_m2", "price_usd"]].describe()
print("\nSummary statistics (area_m2 and price_usd):")
print(summary.round(2))

# ----------------------------------------------------------------------
# 4. Distribution of home sizes (area_m2)
# ----------------------------------------------------------------------
# Histogram of area_m2
plt.figure(figsize=(8, 5))
plt.hist(df["area_m2"], bins=20, edgecolor="black")
plt.xlabel("Area [sq meters]")
plt.ylabel("Frequency")
plt.title("Distribution of Home Sizes")
plt.tight_layout()
plt.savefig(os.path.join("charts", "02_area_histogram.png"), dpi=150)
plt.close()

# Box plot of area_m2
plt.figure(figsize=(8, 3))
plt.boxplot(df["area_m2"], vert=False)
plt.xlabel("Area [sq meters]")
plt.title("Distribution of Home Sizes")
plt.tight_layout()
plt.savefig(os.path.join("charts", "03_area_boxplot.png"), dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 5. Distribution of home prices (price_usd)
# ----------------------------------------------------------------------
# Histogram of price_usd
plt.figure(figsize=(8, 5))
plt.hist(df["price_usd"], bins=20, edgecolor="black")
plt.xlabel("Price [USD]")
plt.ylabel("Frequency")
plt.title("Distribution of Home Prices")
plt.tight_layout()
plt.savefig(os.path.join("charts", "04_price_histogram.png"), dpi=150)
plt.close()

# Box plot of price_usd
plt.figure(figsize=(8, 3))
plt.boxplot(df["price_usd"], vert=False)
plt.xlabel("Price [USD]")
plt.title("Distribution of Home Prices")
plt.tight_layout()
plt.savefig(os.path.join("charts", "05_price_boxplot.png"), dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 6. Property types (house vs apartment)
# ----------------------------------------------------------------------
property_counts = df["property_type"].value_counts()
print("\nProperty type counts:")
print(property_counts)
print("\nProperty type percentages:")
print((property_counts / len(df) * 100).round(1))

plt.figure(figsize=(7, 5))
plt.pie(property_counts, labels=property_counts.index, autopct="%1.1f%%")
plt.title("Property Types")
plt.tight_layout()
plt.savefig(os.path.join("charts", "06_property_type_pie.png"), dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 7. Simple test: check the results are correct
# ----------------------------------------------------------------------
# If the dataset loaded correctly, these checks pass. If anything is
# wrong (wrong file, missing columns), the program stops with an error
# instead of silently giving wrong charts.
assert df.shape == (1736, 6), f"Unexpected shape: {df.shape}"
assert list(df.columns) == [
    "property_type",
    "state",
    "lat",
    "lon",
    "area_m2",
    "price_usd",
], f"Unexpected columns: {list(df.columns)}"
assert top10_states.index[0] == "Distrito Federal"
assert top10_states.iloc[0] == 303

print("\nAll 6 charts saved in the 'charts' folder.")
print("TEST PASSED: dataset shape, columns and top state are correct.")
