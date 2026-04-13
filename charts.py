# -*- coding: utf-8 -*-
"""
charts.py — House Price Prediction: Data Visualizations
=========================================================
This is your da_dashboard.py adapted for use with the Flask app.
Run this in Google Colab or locally.

Make sure train.csv is in your working directory.

Install (Colab):
    !pip install pandas matplotlib seaborn
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load Data ─────────────────────────────────────────────────────────────────
df = pd.read_csv("train.csv")
print(df.head())

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 1 — Sale Price Distribution
# ═══════════════════════════════════════════════════════════════════════════════
plt.figure(figsize=(8, 5))
sns.histplot(df['SalePrice'], kde=True)
plt.title("Sale Price Distribution")
plt.xlabel("Sale Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("chart1_price_distribution.png", dpi=150)
plt.show()

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 2 — Correlation Heatmap
# ═══════════════════════════════════════════════════════════════════════════════
plt.figure(figsize=(10, 8))
corr = df.corr(numeric_only=True)
sns.heatmap(corr, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("chart2_correlation_heatmap.png", dpi=150)
plt.show()

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 3 — Overall Quality vs Sale Price
# ═══════════════════════════════════════════════════════════════════════════════
plt.figure(figsize=(8, 5))
sns.boxplot(x='OverallQual', y='SalePrice', data=df)
plt.title("Overall Quality vs Sale Price")
plt.tight_layout()
plt.savefig("chart3_quality_vs_price.png", dpi=150)
plt.show()

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 4 — Living Area vs Sale Price
# ═══════════════════════════════════════════════════════════════════════════════
plt.figure(figsize=(8, 5))
sns.scatterplot(x='GrLivArea', y='SalePrice', data=df)
plt.title("Living Area vs Sale Price")
plt.tight_layout()
plt.savefig("chart4_living_area_vs_price.png", dpi=150)
plt.show()

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 5 — Garage Cars vs Sale Price
# ═══════════════════════════════════════════════════════════════════════════════
plt.figure(figsize=(8, 5))
sns.boxplot(x='GarageCars', y='SalePrice', data=df)
plt.title("Garage Cars vs Sale Price")
plt.tight_layout()
plt.savefig("chart5_garage_vs_price.png", dpi=150)
plt.show()

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 6 — Affordable vs Premium Houses (Pie)
# ═══════════════════════════════════════════════════════════════════════════════
median_price = df['SalePrice'].median()

df['Category'] = df['SalePrice'].apply(
    lambda x: 'Premium' if x >= median_price else 'Affordable'
)

df['Category'].value_counts().plot(
    kind='pie', autopct='%1.1f%%'
)
plt.title("Affordable vs Premium Houses")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart6_category_pie.png", dpi=150)
plt.show()

print("\n✅ All 6 charts saved as PNG files!")