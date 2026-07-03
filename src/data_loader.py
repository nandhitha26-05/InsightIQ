import pandas as pd
import os

# Load dataset
df = pd.read_excel("data/raw/global_superstore_2016.xlsx")

print("Original Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Convert column names to lowercase and replace spaces with underscores
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("Cleaned Shape:", df.shape)

# Create cleaned folder if it doesn't exist
os.makedirs("data/cleaned", exist_ok=True)

# Save cleaned dataset
df.to_csv("data/cleaned/cleaned_superstore.csv", index=False)

print("\n Cleaned dataset saved successfully!")
print("\nFinal Columns:")
print(df.columns.tolist())