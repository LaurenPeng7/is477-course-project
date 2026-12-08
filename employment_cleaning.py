import pandas as pd
from pathlib import Path
folder = Path(__file__).resolve().parent

df = pd.read_csv(folder / "AFS.csv")

pd.set_option("display.max_columns", None)

print("Dataset shape:", df.shape)
print(df.head())

print(df.info())

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nYear range:")
print(df["TIME_PERIOD"].min(), "-", df["TIME_PERIOD"].max())

print("\nEmployment indicators:")
print(df["INDICATOR_LABEL"].value_counts())

print("\nCountries:")
print(df["REF_AREA_LABEL"].nunique())

print("Missing values:")
print(df.isnull().sum().sort_values(ascending=False).head(15))

print("\nTotal missing employment values:")
print(df["OBS_VALUE"].isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nDuplicate country-indicator-year combinations:")
print(df.duplicated(subset=["REF_AREA", "INDICATOR", "TIME_PERIOD"]).sum())

print("\nEmployment value range:")
print(df["OBS_VALUE"].min(), "-", df["OBS_VALUE"].max())

print("\nObservation statuses:")
print(df["OBS_STATUS_LABEL"].value_counts())

us_df = df[df["REF_AREA"] == "USA"].copy()

print("USA dataset shape:", us_df.shape)

print(us_df[["TIME_PERIOD", "OBS_VALUE", "INDICATOR_LABEL"]].head())

print("\nYear range:")
print(us_df["TIME_PERIOD"].min(), "-", us_df["TIME_PERIOD"].max())

print("\nMissing values:")
print(us_df.isnull().sum().sum())

print("\nDuplicate rows:")
print(us_df.duplicated().sum())

employment_cleaned = us_df[[
    "TIME_PERIOD",
    "REF_AREA_LABEL",
    "INDICATOR_LABEL",
    "OBS_VALUE",
    "UNIT_MEASURE_LABEL",
    "OBS_STATUS_LABEL"
]].copy()

employment_cleaned = employment_cleaned.rename(columns={
    "TIME_PERIOD": "Year",
    "REF_AREA_LABEL": "Country",
    "INDICATOR_LABEL": "Employment_Indicator",
    "OBS_VALUE": "Employment_Share_Percent",
    "UNIT_MEASURE_LABEL": "Unit",
    "OBS_STATUS_LABEL": "Observation_Status"
})

employment_cleaned["Year"] = pd.to_numeric(
    employment_cleaned["Year"], errors="coerce"
).astype("Int64")

employment_cleaned["Employment_Share_Percent"] = pd.to_numeric(
    employment_cleaned["Employment_Share_Percent"], errors="coerce"
)

employment_cleaned = employment_cleaned.sort_values("Year").reset_index(drop=True)

print(employment_cleaned.head(10))
print("\nFinal shape:", employment_cleaned.shape)

print("Missing values:")
print(employment_cleaned.isnull().sum())

print("\nDuplicate rows:")
print(employment_cleaned.duplicated().sum())

print("\nDuplicate years:")
print(employment_cleaned["Year"].duplicated().sum())

print("\nEmployment percentage range:")
print(employment_cleaned["Employment_Share_Percent"].min())
print(employment_cleaned["Employment_Share_Percent"].max())

print("\nYear coverage:")
print(employment_cleaned["Year"].min(), "-", employment_cleaned["Year"].max())

print("\nFinal dataset:")
print(employment_cleaned)

employment_cleaned.to_csv(folder / "employment_cleaned.csv", index=False)

print("CLEAN")

report = {
    "Original rows": len(df),
    "Original columns": len(df.columns),
    "Countries in original dataset": df["REF_AREA"].nunique(),
    "Original missing employment values": df["OBS_VALUE"].isnull().sum(),
    "Original duplicate rows": df.duplicated().sum(),
    "USA rows after filtering": len(employment_cleaned),
    "USA missing values after cleaning": employment_cleaned.isnull().sum().sum(),
    "USA duplicate rows after cleaning": employment_cleaned.duplicated().sum(),
    "First year": employment_cleaned["Year"].min(),
    "Last year": employment_cleaned["Year"].max(),
    "Employment indicator": employment_cleaned["Employment_Indicator"].iloc[0],
    "Employment unit": employment_cleaned["Unit"].iloc[0]
}

for key, value in report.items():
    print(f"{key}: {value}")

pd.Series(report).to_csv(folder / "employment_data_quality_report.csv")

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))

plt.plot(
    employment_cleaned["Year"],
    employment_cleaned["Employment_Share_Percent"],
    marker="o"
)

plt.title("US Off-Farm Employment Share (2000–2024)")
plt.xlabel("Year")
plt.ylabel("Off-Farm Employment Share (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig(folder / "employment_trend.png")
plt.close()

