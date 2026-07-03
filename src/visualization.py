import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
df = pd.read_csv("data/cleaned/cleaned_superstore.csv")

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Sales by Category
sales = df.groupby("category")["sales"].sum()

plt.figure(figsize=(8, 5))
sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig("outputs/sales_by_category.png")
plt.show()

print("✅ Chart saved successfully!")