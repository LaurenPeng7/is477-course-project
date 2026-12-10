from pathlib import Path

import pandas as pd
import pycountry

OUT = Path("results/quality")
OUT.mkdir(parents=True, exist_ok=True)
rows = []
COUNTRY_CODES = {c.alpha_3 for c in pycountry.countries}
names = {}


def add(dataset, check, result):
    rows.append({"dataset": dataset, "check": check, "result": result})


for name in ["FAO_CP", "FAO_EMSTOT", "WB_WDI_AG_PRD_FOOD_XD"]:
    df = pd.read_csv(f"data/raw/{name}.csv", dtype=str)
    values = pd.to_numeric(df["OBS_VALUE"])
    add(name, "rows", len(df))
    add(name, "areas", df["REF_AREA"].nunique())
    add(name, "missing_values", values.isna().sum())
    add(name, "negative_values", (values < 0).sum())
    add(name, "duplicate_keys", df.duplicated(["REF_AREA", "INDICATOR", "TIME_PERIOD"]).sum())
    add(name, "first_period", df["TIME_PERIOD"].min())
    add(name, "last_period", df["TIME_PERIOD"].max())
    add(name, "frequency", ";".join(sorted(df["FREQ"].unique())))
    add(name, "units", ";".join(sorted(df["UNIT_MEASURE"].unique())))
    add(name, "non_country_areas", len(set(df["REF_AREA"]) - COUNTRY_CODES))
    names[name] = df.drop_duplicates("REF_AREA").set_index("REF_AREA")["REF_AREA_LABEL"]

# Countries whose name is spelled differently across sources (why we join on codes)
labels = pd.concat(names, axis=1).dropna()
labels = labels[labels.index.isin(COUNTRY_CODES)]
add("all_sources", "countries_with_name_differences", (labels.nunique(axis=1) > 1).sum())

data = pd.read_csv("data/clean/integrated.csv")
add("integrated", "rows", len(data))
add("integrated", "countries", data["iso3"].nunique())
add("integrated", "missing_values", data.isna().sum().sum())
add("integrated", "duplicate_keys", data.duplicated(["iso3", "year"]).sum())
add("integrated", "countries_with_all_years", (data.groupby("iso3").size() == data["year"].nunique()).sum())
add("integrated", "food_inflation_over_100", (data["food_infl_pct"] > 100).sum())
add("integrated", "production_index_over_200", (data["food_prod_index"] > 200).sum())

prices = pd.read_csv("data/clean/cpi_clean.csv")
base = prices.loc[prices["year"] == 2015, "cpi_food"]
add("accuracy", "food_cpi_2015_median", round(base.median(), 1))
add("accuracy", "food_cpi_2015_min", round(base.min(), 1))
add("accuracy", "food_cpi_2015_max", round(base.max(), 1))

# Compare our food inflation with the rate FAO publishes
cpi = pd.read_csv("data/raw/FAO_CP.csv", usecols=["REF_AREA", "INDICATOR", "TIME_PERIOD", "OBS_VALUE"])
cpi = cpi[cpi["INDICATOR"] == "FAO_CP_23014"].copy()
cpi["year"] = cpi["TIME_PERIOD"].str[:4].astype(int)
published = cpi.groupby(["REF_AREA", "year"])["OBS_VALUE"].mean().reset_index()
both = data.merge(published, left_on=["iso3", "year"], right_on=["REF_AREA", "year"])
gap = (both["food_infl_pct"] - both["OBS_VALUE"]).abs()
add("accuracy", "rows_compared", len(both))
add("accuracy", "median_gap_points", round(gap.median(), 3))
add("accuracy", "percent_within_1_point", round(100 * (gap <= 1).mean(), 1))

report = pd.DataFrame(rows)
report.to_csv(OUT / "quality_report.csv", index=False)
print(report.to_string(index=False))
