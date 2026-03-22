import requests
import pandas as pd
import os

# Function to fetch data from World Bank API
def fetch_indicator(indicator):
    url = f"https://api.worldbank.org/v2/country/all/indicator/{indicator}?format=json&per_page=20000"
    
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"Error fetching data for {indicator}")
        return None
    
    data = response.json()
    
    # Safety check (sometimes API returns unexpected format)
    if not data or len(data) < 2:
        print(f"No data found for {indicator}")
        return None
    
    records = data[1]
    df = pd.DataFrame(records)
    
    return df


# Fetch data
gdp_df = fetch_indicator("NY.GDP.PCAP.CD")
life_df = fetch_indicator("SP.DYN.LE00.IN")

# Check if data loaded properly
if gdp_df is None or life_df is None:
    print("Data fetch failed. Exiting...")
    exit()

# Select only useful columns
gdp_df = gdp_df[["country", "date", "value"]]
life_df = life_df[["country", "date", "value"]]

# Rename columns
gdp_df.columns = ["country", "year", "gdp_per_capita"]
life_df.columns = ["country", "year", "life_expectancy"]

# Extract country name safely
gdp_df["country"] = gdp_df["country"].apply(lambda x: x["value"] if isinstance(x, dict) else x)
life_df["country"] = life_df["country"].apply(lambda x: x["value"] if isinstance(x, dict) else x)

# Convert year to numeric
gdp_df["year"] = pd.to_numeric(gdp_df["year"], errors="coerce")
life_df["year"] = pd.to_numeric(life_df["year"], errors="coerce")

# Drop invalid years
gdp_df = gdp_df.dropna(subset=["year"])
life_df = life_df.dropna(subset=["year"])

# Convert year to int
gdp_df["year"] = gdp_df["year"].astype(int)
life_df["year"] = life_df["year"].astype(int)

# Merge datasets
merged_df = pd.merge(gdp_df, life_df, on=["country", "year"], how="inner")

# Drop missing values
merged_df = merged_df.dropna()

# Create correct output path (go one level up)
output_path = os.path.join("..", "data", "cleaned_worldbank_data.csv")

# Ensure directory exists
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# Save file
merged_df.to_csv(output_path, index=False)

print("✅ Data extraction and cleaning completed successfully!")
print(f"📁 File saved at: {output_path}")
print(f"📊 Total rows: {len(merged_df)}")