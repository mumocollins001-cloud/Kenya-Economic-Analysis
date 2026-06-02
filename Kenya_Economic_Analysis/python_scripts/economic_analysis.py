# ===================================
# IMPORT LIBRARIES
# ===================================

import pandas as pd

import matplotlib.pyplot as plt

# ===================================
# LOAD CLEAN DATA
# ===================================

df = pd.read_csv(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\data\kenya_economic_analysis.csv"
)

print(df.head())
# ===================================
# DATA OVERVIEW
# ===================================

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)
# ===================================
# SUMMARY STATISTICS
# ===================================

print("\nSummary Statistics:")
print(df.describe())
# ===================================
# BEST AND WORST GDP YEARS
# ===================================

print("\nHighest GDP Growth Year:")
print(
    df.loc[
        df["GDP_Growth"].idxmax()
    ]
)

print("\nLowest GDP Growth Year:")
print(
    df.loc[
        df["GDP_Growth"].idxmin()
    ]
)

# ===================================
# HIGHEST AND LOWEST INFLATION YEARS
# ===================================

print("\nHighest Inflation Year:")
print(
    df.loc[
        df["Inflation"].idxmax()
    ]
)

print("\nLowest Inflation Year:")
print(
    df.loc[
        df["Inflation"].idxmin()
    ]
)
# ===================================
# GDP GROWTH TREND
# ===================================

plt.figure(figsize=(10,5))

plt.plot(
    df["Year"],
    df["GDP_Growth"]
)

plt.title("Kenya GDP Growth (2000-2025)")
plt.xlabel("Year")
plt.ylabel("GDP Growth (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\outputs\gdp_growth_trend.png"
)

plt.show()
# ===================================
# INFLATION TREND
# ===================================

plt.figure(figsize=(10,5))

plt.plot(
    df["Year"],
    df["Inflation"]
)

plt.title("Kenya Inflation Rate (2000-2025)")
plt.xlabel("Year")
plt.ylabel("Inflation (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\outputs\inflation_trend.png"
)

plt.show()
# ===================================
# UNEMPLOYMENT TREND
# ===================================

plt.figure(figsize=(10,5))

plt.plot(
    df["Year"],
    df["Unemployment"]
)

plt.title("Kenya Unemployment Rate (2000-2025)")
plt.xlabel("Year")
plt.ylabel("Unemployment (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\outputs\unemployment_trend.png"
)

plt.show()
# ===================================
# CORRELATION ANALYSIS
# ===================================

print("\nCorrelation Matrix:")
print(
    df[
        ["GDP_Growth", "Inflation", "Unemployment"]
    ].corr()
)
# ===================================
# GDP GROWTH VS UNEMPLOYMENT
# ===================================

plt.figure(figsize=(8,5))

plt.scatter(
    df["GDP_Growth"],
    df["Unemployment"]
)

plt.title("GDP Growth vs Unemployment")
plt.xlabel("GDP Growth (%)")
plt.ylabel("Unemployment (%)")

plt.tight_layout()

plt.savefig(
    r"C:\Users\ADMIN\Desktop\Kenya_Economic_Analysis\outputs\gdp_vs_unemployment.png"
)

plt.show()