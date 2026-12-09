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
