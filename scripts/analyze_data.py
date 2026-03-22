import pandas as pd

# Load cleaned data
df = pd.read_csv("../data/final_cleaned_data.csv")

print("Total rows:", len(df))

# 🔹 1. Average life expectancy by country
avg_life = df.groupby("country")["life_expectancy"].mean().reset_index()

print("\nTop 10 countries by life expectancy:")
print(avg_life.sort_values(by="life_expectancy", ascending=False).head(10))


# 🔹 2. Average GDP by country
avg_gdp = df.groupby("country")["gdp_per_capita"].mean().reset_index()

print("\nTop 10 countries by GDP:")
print(avg_gdp.sort_values(by="gdp_per_capita", ascending=False).head(10))


# 🔹 3. Correlation between GDP and Life Expectancy
correlation = df["gdp_per_capita"].corr(df["life_expectancy"])

print("\nCorrelation between GDP and Life Expectancy:", correlation)


# 🔹 4. Trend over time (global average per year)
yearly_trend = df.groupby("year")[["gdp_per_capita", "life_expectancy"]].mean().reset_index()

print("\nYearly trend sample:")
print(yearly_trend.head())


# Save results for dashboard use (optional)
yearly_trend.to_csv("../data/yearly_trend.csv", index=False)

print("\n✅ Analysis completed!")