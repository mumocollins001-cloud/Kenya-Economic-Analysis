import pandas as pd

df = pd.read_csv(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\data\kenya_economic_indicators.csv",
    skiprows=4
)

# Search for GDP
print("\n===== GDP =====")
print(
    df[df["Indicator Name"].str.contains("GDP", case=False, na=False)]
    ["Indicator Name"]
    .drop_duplicates()
)

# Search for Inflation
print("\n===== INFLATION =====")
print(
    df[df["Indicator Name"].str.contains("inflation", case=False, na=False)]
    ["Indicator Name"]
    .drop_duplicates()
)

# Search for Unemployment
print("\n===== UNEMPLOYMENT =====")
print(
    df[df["Indicator Name"].str.contains("unemployment", case=False, na=False)]
    ["Indicator Name"]
    .drop_duplicates()
)
print(
    df[df["Indicator Name"].str.contains("GDP growth", case=False, na=False)]
    [["Indicator Name", "Indicator Code"]]
)
print(
    df[df["Indicator Name"].str.contains(
        "Inflation, consumer prices",
        case=False,
        na=False
    )]
    [["Indicator Name", "Indicator Code"]]
)
print(
    df[df["Indicator Name"].str.contains(
        "Unemployment, total",
        case=False,
        na=False
    )]
    [["Indicator Name", "Indicator Code"]]
)