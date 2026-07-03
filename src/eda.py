import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned/cleaned_superstore.csv")

print("=" * 50)
print("InsightIQ - Exploratory Data Analysis")
print("=" * 50)

print("\nDataset Shape:")
print(df.shape)

print("\nSummary Statistics:")
print(df.describe())

print("\nTop 10 Products by Sales:")
print(df.groupby("product_name")["sales"].sum().sort_values(ascending=False).head(10))

print("\nTop 10 Customers by Sales:")
print(df.groupby("customer_name")["sales"].sum().sort_values(ascending=False).head(10))

print("\nSales by Category:")
print(df.groupby("category")["sales"].sum())

print("\nProfit by Category:")
print(df.groupby("category")["profit"].sum())

print("\nTop 10 Countries by Sales:")
print(df.groupby("country")["sales"].sum().sort_values(ascending=False).head(10))