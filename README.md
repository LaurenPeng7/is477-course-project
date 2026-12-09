# Food Prices, Food Production, and Agrifood Emissions Across Countries

## Contributors
- Lauren Peng
- Kevin Ting
- Vanisha Janaki
- Ranveer Ganna

## Summary

Food systems are a major source of greenhouse gas emissions. In addition, food price inflation affects what households can afford. While these two social issues seem separate, our project brings them together to question how food prices and production relate to emissions from agrifood systems across countries.

Our research question: How are food price inflation and changes in food production associated with changes in agrifood-system greenhouse gas emissions across countries from 2001-2021?

We combined 3 datasets from World Bank Data360. The first dataset reports total greenhouse gas emissions from agrifood systems in kilotonnes of carbon dioxide equivalent. The second one is the World Bank's food production index, measuring food ouput relative to a 2014-2016 baseline. The third dataset contains monthly consumer price indices for food and all goods. All 3 identify locations with 3-letter country codes and report time periods, so they can be linked by country and year.

Our workflow removes regional and income-group totals, drops missing observations, and converts monthly price data into annual averages, keeping only years with all 12 months. Then, we calculate yearly inflation and join the 3 sources, keeping only the countries/years present in all of them. The final table results in 3,843 rows covering 186 countries from 2001-2021, with no missing values.

We had to make some changes over the course of the semester, since we first planned to study the US using employment in agrifood systems, but that dataset's employment data only reported the off-farm share. We replaced employment with the food production index and expanded to a global comparison, allowing for more observations and variation.

For the 178 countries with data for every year, the median country's food production index rose about 38% between 2001-2021. During the same period, food consumer prices rose about 135% and agrifood emissions rose about 23%. This shows emissions grew slower than food production.

Food price inflation also varied widely, as across all countries and years, the median was about 4% and the yearly median peaked at 12.4% in 2008. However, 22 country/years in eight countries exceeded 100%, with Venezuela being the most extreme. We kept these values because they reflect real economic crises, not errors. Since extremes can potentially distort averages and Pearson correlations, we also report the medians and Spearman correlations, which are less sensitive to outliers. The results describe patterns, and shouldn't be interpreted as proof of cause and effect. 

The relationships year-to-year were weak, as changes in food production had a small positive association with changes in emissions in the same year, with Spearman correlation = 0.14 and Pearson = 0.05. Food price inflation showed almost no association with emissions changes, with Spearman correlation = 0.05, and Pearson close to 0. Looking 1-3 years ahead didn't reveal stronger relationships, and all correlations remained weak (below 0.08).

Our results suggest short-term movements in food prices and output don't significantly inform us about short-term movements in emissions. They don't show that one causes or does not cause another, and land use, farming methods, trade, policy, and measurement differences could all matter, and our analysis does not control for them.

## Data profile

All three datasets come from World Bank Data360 as CSV files in the same layout. Each row is one observation, with a country or region code, an indicator, a time period and a value. They contain national and regional statistics, not information about individual people.

### 1. Agrifood-system emissions (from FAO)
- File: [data/raw/FAO_EMSTOT.csv](data/raw/FAO_EMSTOT.csv)
- Size: 12,639 rows, 37 columns, 237 areas
- Coverage: annual, 1961 to 2021
- Content: total greenhouse gas emissions from agrifood systems, in kilotonnes of CO2 equivalent
- Role: the outcome in our research question

### 2. Food production index (World Bank)
- File: [data/raw/WB_WDI_AG_PRD_FOOD_XD.csv](data/raw/WB_WDI_AG_PRD_FOOD_XD.csv)
- Size: 14,152 rows, 41 columns, 243 areas
- Coverage: annual, 1961 to 2024
- Content: food output relative to the 2014 to 2016 average (set to 100). The original source is FAO.
- Role: measures changes in how much food each country produces. Because it is an index, it compares change over time, not the total size of production between countries.

### 3. Consumer price indices (from FAO)
- File: `data/raw/FAO_CP.csv`, downloaded by script because it is over 50 MB
- Size: 189,117 rows, 41 columns, 207 areas
- Coverage: monthly, January 2000 to March 2026
- Content: general price index, food price index (both 2015 = 100) and food price inflation
- Role: measures food price inflation

### Connection
All three use 3-letter country codes and report a year, so we join them on country and year.

### Legal and ethical considerations
FAO databases and the World Bank food production indicator are published under the Creative Commons Attribution 4.0 license. This allows reuse and redistribution if the source is credited. FAO also applies its own database terms of use. We credit both providers in our references and describe the changes we made. The main ethical concern is fair interpretation: different countries have different capabilities in how well they can collect statistics, and our results should not be used to rank or blame individual countries.

## Data quality

We checked the raw files before joining them and the combined table afterward. The checks are in [quality_check.py](quality_check.py).

### Accuracy
These are published statistics, so we cannot compare them with the real world directly. Instead we checked whether values behave as their definitions say they should. The price indices use 2015 as the base year, so each country's 2015 average should be close to 100. The median was 100.0, but some countries differed, with food values from 91.7 to 109.7. We also calculated food inflation ourselves from the price index and compared it with the inflation rate FAO publishes. Across all 3,843 rows, the median difference was 0.014 percentage points, and 98.5% were within one point. This suggests our monthly-to-annual conversion worked. Emissions and production values had no negative numbers. We found extreme values, with 22 country-years with food inflation above 100% and 6 with a production index above 200. We kept them because we had no evidence they were errors, but they can strongly affect averages and Pearson correlations.

### Completeness
The emissions and production files had no missing values in the rows provided. The price file had 81 missing values. However, a file with no blank values can still be incomplete, because a country or year may have no row at all. In the combined table, 79.4% of emissions rows, 94.6% of production rows and 90.6% of annual price rows found a match between 2001 and 2021. Many unmatched places are small territories without a production index or price data. Countries such as Cuba, Eritrea and North Korea are also missing. The final table has no blank values, and 178 of its 186 countries appear in all 21 years. Our results therefore represent countries with available data, not the whole world.

### Timeliness
The sources end at different times: emissions in 2021, the production index in 2024 and prices in March 2026. Emissions therefore limit our analysis to 2021. Our results include the first part of the COVID-19 period but not the food price increases of 2022. The price index begins in 2000, and inflation needs a previous year, so our combined data begins in 2001. The data is suitable for studying long-term patterns but not current conditions.

### Consistency
The three files share the same column layout and country codes, which made integration feasible. They differ in frequency (monthly or annual), units (kilotonnes or index) and index base years (2015 or 2014 to 2016). The files also mix countries with regional and income-group totals, which would count some countries twice. We found no duplicate rows for the same area, indicator and period. After joining, each country and year appears exactly once, and the code stops with an error if a source has duplicates. Country names are taken from one file, so spelling differences cannot break the join.

## Data cleaning

All cleaning is done by [data_cleaning.py](data_cleaning.py). The raw files are not edited.

| Problem found | What we did |
|---|---|
| Regional and income-group totals mixed with countries | Kept only current ISO 3166-1 country codes. This also removes former entities such as the Netherlands Antilles and Serbia and Montenegro. |
| Missing values in the price data | Removed rows marked as missing |
| Many columns not needed for analysis | Kept country code, name, indicator, period and value |
| Prices are monthly but other data is annual | Averaged each year's months |
| Some years have fewer than 12 months | Removed incomplete years |
| Inflation needs the previous year | Calculated it only when the previous year exists |
| Sources cover different years and countries | Kept only matching country-years from 2000 to 2021 |

The cleaned files are [emissions_clean.csv](data/clean/emissions_clean.csv) (12,417 rows), [fpi_clean.csv](data/clean/fpi_clean.csv) (11,396 rows) and [cpi_clean.csv](data/clean/cpi_clean.csv) (5,239 rows). The combined file is [integrated.csv](data/clean/integrated.csv) (3,843 rows).

## Key files

- [`acquire_data.py`](acquire_data.py): downloads the raw datasets and verifies their SHA-256 checksums
- [`data_cleaning.py`](data_cleaning.py): cleans the three raw datasets and integrates them on `(iso3, year)`
- [`docs/integration.md`](docs/integration.md): linkage key, harmonization steps, join procedure and match rates
- [`data/clean/integrated.csv`](data/clean/integrated.csv): integrated analysis table
- [`data/clean/integration_report.csv`](data/clean/integration_report.csv): per-source match statistics

## Data acquisition

Run `python acquire_data.py` to download the raw data into `data/raw/` and check
each file against its recorded SHA-256 checksum. Files that are already present
and pass the check are not downloaded again. The script exits with an
error if any file is missing or fails its checksum.

| File | Size | Source | SHA-256 |
|---|---|---|---|
| `FAO_CP.csv` | 83 MB | [World Bank Data360](https://data360files.worldbank.org/data360-data/data/FAO_CP/FAO_CP.csv); archived copy on [Box](https://uofi.box.com/s/rggh647a57c08sz0mu2syjgg3qnx497p) | `13f5880792dedec9fefa9ed89be3f5db37df0f5526ea35da5d91ad5f8ffcc13e` |
| `FAO_EMSTOT.csv` | 4.8 MB | [World Bank Data360](https://data360files.worldbank.org/data360-data/data/FAO_EMSTOT/FAO_EMSTOT.csv); also committed in this repository | `d0a4210bc616e7b4ed4c15a869784657c3f72d668de9004569d3d15c4e657fed` |
| `WB_WDI_AG_PRD_FOOD_XD.csv` | 5.2 MB | [World Bank Data360](https://data360files.worldbank.org/data360-data/data/WB_WDI/WB_WDI_AG_PRD_FOOD_XD.csv); also committed in this repository | `6dee1e330cb52c9b7ea758dfbfba06e24afc96799af0061450a7635ecbeaf1ea` |

`FAO_CP.csv` is larger than 50 MB, so it is not committed. If Data360 has
updated the file since our snapshot, its checksum will no longer match, and the
script falls back to the archived copy on Box.
