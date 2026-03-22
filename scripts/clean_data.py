import pandas as pd

# Load data
df = pd.read_csv("../data/cleaned_worldbank_data.csv")

print("Original rows:", len(df))

# ❌ Remove aggregate regions (not real countries)
exclude_keywords = [
    "World", "income", "IBRD", "IDA", "Euro area", "OECD", "Asia", "Europe"
]

for word in exclude_keywords:
    df = df[~df["country"].str.contains(word, case=False, na=False)]

# 📅 Keep only recent data (last 20 years)
df = df[df["year"] >= 2000]

# 📊 Remove extreme outliers (optional but smart)
df = df[df["gdp_per_capita"] < 100000]

# Sort data
df = df.sort_values(by=["country", "year"])

# Reset index
df = df.reset_index(drop=True)

print("Cleaned rows:", len(df))

# Save cleaned version
df.to_csv("../data/final_cleaned_data.csv", index=False)

print("✅ Final cleaned dataset saved!")