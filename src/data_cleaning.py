import pandas as pd
import numpy as np
file_path = r"d:\Task-1\dataset\ApexPlanet_DataAnalytics_Dataset.xlsx"
df = pd.read_excel(file_path)

print("="*60)
print("DATASET LOADED")
print("="*60)

print(df.head())
print("\nShape :", df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

print("\nSummary")
print(df.describe(include="all"))
print("\nMissing Values")
print(df.isnull().sum())
numeric = df.select_dtypes(include=np.number).columns
df[numeric] = df[numeric].fillna(df[numeric].median())
objects = df.select_dtypes(include='object').columns
for col in objects:
    df[col] = df[col].fillna("Unknown")
duplicates = df.duplicated().sum()
print("\nDuplicate Records :", duplicates)

df.drop_duplicates(inplace=True)
text_cols = df.select_dtypes(include='object').columns

for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()
if "Order_Date" in df.columns:
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")


if "Order_Date" in df.columns:
    df["Order_Year"] = df["Order_Date"].dt.year
    df["Order_Month"] = df["Order_Date"].dt.month_name()

if "Age" in df.columns:
    df["Age_Group"] = pd.cut(
        df["Age"],
        bins=[0, 18, 30, 45, 60, 100],
        labels=["Teen", "Young Adult", "Adult", "Middle Age", "Senior"]
    )

if "Total_Sales" in df.columns and pd.api.types.is_numeric_dtype(df["Total_Sales"]):

    Q1 = df["Total_Sales"].quantile(0.25)
    Q3 = df["Total_Sales"].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df["Total_Sales"] < lower) | (df["Total_Sales"] > upper)]

    print("\nOutliers :", len(outliers))
output_path = r"d:\Task-1\dataset\Cleaned_Data.xlsx"
df.to_excel(output_path, index=False)

print("\nCleaning Completed Successfully!")
print("Saved :", output_path)