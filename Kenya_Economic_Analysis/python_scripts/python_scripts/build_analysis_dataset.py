import pandas as pd

# ===================================
# LOAD DATA
# ===================================

df = pd.read_csv(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\data\kenya_economic_indicators.csv",
    skiprows=4
)

# ===================================
# KEEP ONLY REQUIRED INDICATORS
# ===================================

indicators = [
    "GDP growth (annual %)",
    "Inflation, consumer prices (annual %)",
    "Unemployment, total (% of total labor force) (modeled ILO estimate)"
]

filtered = df[
    df["Indicator Name"].isin(indicators)
]

# ===================================
# CHECK RESULT
# ===================================

print(filtered[["Indicator Name", "Indicator Code"]])
# ===================================
# KEEP YEARS 2000-2025
# ===================================

years = [str(year) for year in range(2000, 2026)]

analysis_data = filtered[
    ["Indicator Name"] + years
]

print(analysis_data.head())
# ===================================
# TRANSPOSE DATA
# ===================================

analysis_data = analysis_data.set_index("Indicator Name")

analysis_data = analysis_data.transpose()

print(analysis_data.head())
# ===================================
# RENAME COLUMNS
# ===================================

analysis_data.columns = [
    "Unemployment",
    "GDP_Growth",
    "Inflation"
]

print(analysis_data.head())
# ===================================
# CREATE YEAR COLUMN
# ===================================

analysis_data = analysis_data.reset_index()

analysis_data.rename(
    columns={"index": "Year"},
    inplace=True
)

print(analysis_data.head())
# ===================================
# EXPORT CLEAN DATASET
# ===================================

analysis_data.to_csv(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\data\kenya_economic_analysis.csv",
    index=False
)

print("\nDataset exported successfully.")