# Data Integration and Linkage Key

This document describes how the project's three datasets are combined into one
analysis table, `data/clean/integrated.csv`. The integration is performed by
[`data_cleaning.py`](../data_cleaning.py).

## Source datasets

All three datasets were downloaded from the World Bank Data360 portal in its
standard SDMX-style CSV layout (`REF_AREA`, `TIME_PERIOD`, `OBS_VALUE`, …).

| Dataset | Raw file | Indicator(s) used | Frequency | Unit |
|---|---|---|---|---|
| FAO agrifood-system emissions | `data/raw/FAO_EMSTOT.csv` | `FAO_EMSTOT_6518`: Greenhouse gas emissions (CO2eq, AR5) generated from agrifood systems | Annual | Kilotonnes CO2eq |
| World Bank food production index | `data/raw/WB_WDI_AG_PRD_FOOD_XD.csv` | `WB_WDI_AG_PRD_FOOD_XD`: Food production index | Annual | Index (2014–2016 = 100) |
| FAO consumer prices | `data/raw/FAO_CP.csv` | `FAO_CP_23013`: Consumer prices, food indices; `FAO_CP_23012`: Consumer prices, general indices | Monthly | Index (2015 = 100) |

The datasets complement each other: emissions measure the environmental side of
food systems, the production index measures output, and consumer prices measure
what consumers pay.

## Linkage key

The composite key **`(iso3, year)`** joins the datasets.

| Key field | Definition | Derived from |
|---|---|---|
| `iso3` | ISO 3166-1 alpha-3 country code (e.g. `USA`, `IND`) | `REF_AREA` in every raw file |
| `year` | Calendar year (integer) | `TIME_PERIOD`: used as-is for annual data; the first four characters of `YYYY-MM` for monthly CPI |

Each `(iso3, year)` pair identifies exactly one row in every cleaned dataset and
in the integrated table. The script enforces this with
`merge(..., validate="one_to_one")`, which fails if any source contains a
duplicate key.

All three sources share the same `REF_AREA` coding, so no name matching or
crosswalk table is needed. Country names (`country`) are taken from the
emissions file only. The other datasets' name columns are dropped before
joining, so name spelling differences cannot affect the join.

## Harmonizing each dataset to the key

Before joining, each dataset is reduced to one value per `(iso3, year)`:

1. **Countries only.** Rows whose `REF_AREA` is not a valid ISO 3166-1 alpha-3
   code (as listed by the `pycountry` package) are removed. This drops regional
   and income-group aggregates such as World, Africa, and high-income countries,
   which would otherwise double-count.
2. **Missing observations.** Rows flagged `OBS_STATUS = "O"` (missing value)
   and rows with non-numeric `OBS_VALUE` are removed.
3. **Emissions and food production index.** These are already annual, with one
   value per country-year, so they are used as-is.
4. **Consumer prices (monthly → annual).**
   - Each country's monthly food and general CPI values are averaged into an
     annual mean.
   - A country-year is kept only if all **12 months** are present, so partial
     years cannot skew the annual average.
   - A country-year is kept only if **both** the food and general CPI exist.
   - Annual inflation is calculated as
     `(CPI_year / CPI_previous_year − 1) × 100`, separately for food
     (`food_infl_pct`) and general (`general_infl_pct`) prices. It is
     calculated only when the previous year is also present, so a gap in the
     series never produces a multi-year change labeled as one year.

## Join procedure

```
emissions  ⋈(iso3, year)  food_production_index  ⋈(iso3, year)  cpi
```

- **Join type:** inner join. A row appears in the integrated table only if all
  three sources have a value for that country-year.
- **Time window:** years 2000–2021 (`START_YEAR`, `END_YEAR` in the script).
  This is the period all three sources cover.
- **Inflation required:** rows without `food_infl_pct` are dropped. The 2000
  rows therefore drop out because they have no previous year, and the effective
  range is **2001–2021**.

## Result

`data/clean/integrated.csv` has **3,843 rows** covering **186 countries** from
**2001 to 2021** (181–185 countries per year), with no missing values.

| Column | Source | Description |
|---|---|---|
| `iso3` | key | ISO 3166-1 alpha-3 country code |
| `country` | emissions | Country name |
| `year` | key | Calendar year |
| `ghg_afs_kt` | emissions | Agrifood-system GHG emissions, kt CO2eq |
| `food_prod_index` | food production index | Food production index, 2014–2016 = 100 |
| `cpi_food` | CPI | Annual mean food CPI, 2015 = 100 |
| `cpi_general` | CPI | Annual mean general CPI, 2015 = 100 |
| `food_infl_pct` | CPI (derived) | Year-over-year food price inflation, % |
| `general_infl_pct` | CPI (derived) | Year-over-year general inflation, % |

## Match rates

Each run of the script writes match statistics to
`data/clean/integration_report.csv`. Within 2001–2021:

| Source | Rows in window | Rows matched | Match rate | Countries | Countries matched |
|---|---|---|---|---|---|
| Emissions | 4,840 | 3,843 | 79.4% | 232 | 186 |
| Food production index | 4,063 | 3,843 | 94.6% | 195 | 186 |
| CPI | 4,240 | 3,843 | 90.6% | 204 | 186 |

**Which countries are lost, and why:**

- **Small territories and dependencies** (e.g. Aruba, Bermuda, Greenland, Guam,
  the Cayman Islands, Réunion, Martinique) appear in the emissions data but
  have no World Bank food production index, and often no FAO CPI.
- **Countries with no usable CPI data:** Cuba, Eritrea, North Korea,
  Turkmenistan, the Faroe Islands, the Marshall Islands, Nauru and Tuvalu have
  no FAO consumer price series. Guyana has a general CPI but no food CPI.
- **Territories present only in the CPI data** (Åland Islands, Curaçao) have no
  matching emissions or production series.

The full list of unmatched country codes for each source is in the
`countries_unmatched` column of `integration_report.csv`. The countries that
are lost are mostly small and contribute little to global totals, but
conclusions about very small island economies should be drawn with caution.
