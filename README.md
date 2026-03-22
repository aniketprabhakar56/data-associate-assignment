# Economic Growth vs Health Outcomes

## Overview
This project analyzes the relationship between economic development and health outcomes using public datasets. The goal is to understand whether higher GDP per capita leads to better life expectancy across countries.

---

## Data Sources
- World Bank Open Data API
- Indicators used:
  - GDP per capita
  - Life expectancy

---

## Project Workflow
1. Data extraction using World Bank API (Python)
2. Data cleaning and preprocessing
   - Removed aggregate regions
   - Handled missing values
3. Data transformation and merging (country, year)
4. Data analysis (aggregation, correlation)
5. Dashboard creation using Power BI

---

## Key Insights
- There is a positive relationship between GDP and life expectancy
- Higher-income countries tend to have better health outcomes
- Some countries perform well despite lower GDP
- Global life expectancy has improved over time

---

## Tools Used
- Python (pandas, requests)
- Power BI

---

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Run scripts:
   python scripts/extract_worldbank.py  
   python scripts/clean_data.py  
   python scripts/analyze_data.py  

---

## Dashboard
Dashboard file and screenshots are available in the `dashboard/` folder.

---

## Presentation
Presentation slides are available in the `presentation/` folder.