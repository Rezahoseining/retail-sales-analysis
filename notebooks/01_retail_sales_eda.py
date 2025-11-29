# ============================================================
# Retail Sales EDA Script - Professional Version
# Author: Reza (Your Data Analyst Portfolio Project)
# ============================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1) مسیر حرفه‌ای فایل CSV
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # یک پوشه بالاتر از notebooks
csv_path = os.path.join(BASE_DIR, "data", "raw_superstore.csv")        # داخل پوشه data

print(f"[INFO] Loading data from: {csv_path}")

# -----------------------------
# 2) خواندن دیتاست با بررسی encoding
# -----------------------------
try:
    df = pd.read_csv(csv_path, encoding="utf-8")
except UnicodeDecodeError:
    print("[WARNING] UTF-8 failed, trying latin1 encoding...")
    df = pd.read_csv(csv_path, encoding="latin1")

print("\n[INFO] Data Loaded Successfully!")
print(df.head())
print(df.info())
print(df.describe())

# -----------------------------
# 3) Preprocessing
# -----------------------------
print("\n[INFO] Preprocessing data...")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

# -----------------------------
# 4) تحلیل فروش ماهانه
# -----------------------------
print("\n[INFO] Generating Monthly Sales Trend...")

monthly_sales = df.groupby(["Year", "Month"])["Sales"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Time (Year-Month)")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------
# 5) فروش بر اساس دسته‌بندی
# -----------------------------
print("[INFO] Generating Category Sales Chart...")

plt.figure(figsize=(10, 6))
sns.barplot(data=df, x="Category", y="Sales", estimator=sum, ci=None)
plt.title("Total Sales by Category")
plt.tight_layout()
plt.show()

# -----------------------------
# 6) ذخیره خروجی‌ها
# -----------------------------
output_path = os.path.join(BASE_DIR, "data", "eda_output.csv")
monthly_sales.to_csv(output_path)

print(f"[INFO] Monthly Sales CSV saved to: {output_path}")
print("\n[INFO] EDA Completed Successfully!")
