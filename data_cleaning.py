from pathlib import Path

import pandas as pd
import pycountry

RAW = Path("data/raw")
OUT = Path("data/clean")
START_YEAR, END_YEAR = 2000, 2021

COUNTRY_CODES = {c.alpha_3 for c in pycountry.countries}


def load(filename):
    df = pd.read_csv(RAW / filename, dtype=str)
    df = df[df["REF_AREA"].isin(COUNTRY_CODES) & (df["OBS_STATUS"] != "O")]
    return pd.DataFrame({
        "iso3": df["REF_AREA"],
        "country": df["REF_AREA_LABEL"],
        "indicator": df["INDICATOR"],
        "period": df["TIME_PERIOD"],
        "value": pd.to_numeric(df["OBS_VALUE"]),
    }).dropna(subset=["value"])


def clean_annual(filename, value_name):
    df = load(filename)
    df["year"] = df["period"].astype(int)
    df = df.rename(columns={"value": value_name})
    return df[["iso3", "country", "year", value_name]].sort_values(["iso3", "year"])


def clean_cpi():
    df = load("FAO_CP.csv")
    df = df[df["indicator"].isin(["FAO_CP_23013", "FAO_CP_23012"])]
    df["var"] = df["indicator"].map({"FAO_CP_23013": "cpi_food",
                                     "FAO_CP_23012": "cpi_general"})
    df["year"] = df["period"].str[:4].astype(int)

    annual = (df.groupby(["iso3", "country", "year", "var"])["value"]
                .agg(["mean", "count"]).reset_index())
    annual = annual[annual["count"] == 12]
    annual = (annual.pivot(index=["iso3", "country", "year"], columns="var", values="mean")
                    .dropna().reset_index().rename_axis(columns=None)
                    .sort_values(["iso3", "year"]))

    prev = annual.groupby("iso3").shift(1)
    consecutive = prev["year"] == annual["year"] - 1
    annual["food_infl_pct"] = ((annual["cpi_food"] / prev["cpi_food"] - 1) * 100).where(consecutive)
    annual["general_infl_pct"] = ((annual["cpi_general"] / prev["cpi_general"] - 1) * 100).where(consecutive)
    return annual


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    emissions = clean_annual("FAO_EMSTOT.csv", "ghg_afs_kt")
    fpi = clean_annual("WB_WDI_AG_PRD_FOOD_XD.csv", "food_prod_index")
    cpi = clean_cpi()

    emissions.to_csv(OUT / "emissions_clean.csv", index=False)
    fpi.to_csv(OUT / "fpi_clean.csv", index=False)
    cpi.to_csv(OUT / "cpi_clean.csv", index=False)

    keys = ["iso3", "year"]
    integrated = (emissions
                  .merge(fpi.drop(columns="country"), on=keys)
                  .merge(cpi.drop(columns="country"), on=keys))
    integrated = integrated[integrated["year"].between(START_YEAR, END_YEAR)]
    integrated = integrated.dropna(subset=["food_infl_pct"])
    integrated.to_csv(OUT / "integrated.csv", index=False)

    print(f"emissions:  {len(emissions):,} rows")
    print(f"fpi:        {len(fpi):,} rows")
    print(f"cpi:        {len(cpi):,} rows")
    print(f"integrated: {len(integrated):,} rows, {integrated.iso3.nunique()} countries, "
          f"{integrated.year.min()}-{integrated.year.max()}")


if __name__ == "__main__":
    main()