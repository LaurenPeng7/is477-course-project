# Food Prices, Food Production, and Agrifood Emissions Across Countries

## Contributors

Each member had a planned role. Because the project changed design partway through, the work each person did in the final repository is listed under their role. Work on the earlier United States design is kept in the [status-report release](https://github.com/LaurenPeng7/is477-course-project/releases/tag/status-report).

- **Lauren Peng**: Project & Team Coordination (coordinate role division, track deadlines, lead development and organization of all project requirements, ensure equal contributions for each member, confirm all requirements are met, submit project)
  - Final repository: analysis script [analysis.py](analysis.py) and its outputs in [results/analysis](results/analysis); [DATA_LICENSE.md](DATA_LICENSE.md); Data lifecycle and Storage and organization sections; project plan and repository setup
  - Earlier design: first cleaning scripts for the employment, emissions and price data
- **Kevin Ting**: Data Integration & Cleansing (inspect datasets, identify shared key variables/attributes across the three datasets, develop a plan for cleaning, standardizing, and merging the datasets)
  - Final repository: switch to the global three-dataset design; cleaning and integration script [data_cleaning.py](data_cleaning.py); integration documentation [docs/integration.md](docs/integration.md) and match report; data folder layout and Box archive of the price file
  - Earlier design: cleaning script for the consumer price data
- **Vanisha Janaki**: Data Acquisition & Documentation (locate and download datasets, verify sources, inspect structure and quality, relate datasets to each other, document variables and limitations of datasets)
  - Final repository: quality assessment [quality_check.py](quality_check.py); workflow [run_all.py](run_all.py) and [requirements.txt](requirements.txt); [data dictionary](docs/data_dictionary.md), [metadata](docs/metadata.json) and [LICENSE](LICENSE); most of the written report in this README
  - Earlier design: sourcing the original datasets; employment cleaning notebook
- **Ranveer Ganna**: Exploratory Data Analysis & Research (refine research question to ensure it is answerable by the datasets, investigate trends and potential relationships between datasets, identify appropriate analytical methods to document in project plan)
  - Final repository: acquisition script [acquire_data.py](acquire_data.py) with SHA-256 verification
  - Earlier design: first integration and exploratory analysis scripts; lead author of the [interim status report](previous_parts/StatusReport.md)

## Summary

Food systems are a major source of greenhouse gas emissions. In addition, food price inflation affects what households can afford. While these two social issues seem separate, our project brings them together to question how food prices and production relate to emissions from agrifood systems across countries.

Our research question: How are food price inflation and changes in food production associated with changes in agrifood-system greenhouse gas emissions across countries from 2001-2021?

We combined 3 datasets from World Bank Data360. The first dataset reports total greenhouse gas emissions from agrifood systems in kilotonnes of carbon dioxide equivalent. The second one is the World Bank's food production index, measuring food output relative to a 2014-2016 baseline. The third dataset contains monthly consumer price indices for food and all goods. All 3 identify locations with 3-letter country codes and report time periods, so they can be linked by country and year.

Our workflow removes regional and income-group totals, drops missing observations, and converts monthly price data into annual averages, keeping only years with all 12 months. Then, we calculate yearly inflation and join the 3 sources, keeping only the countries/years present in all of them. The final table results in 3,843 rows covering 186 countries from 2001-2021, with no missing values.

We had to make some changes over the course of the semester, since we first planned to study the US using employment in agrifood systems, but that dataset's employment data only reported the off-farm share. We replaced employment with the food production index and expanded to a global comparison, allowing for more observations and variation.

For the 178 countries with data for every year, the median country's food production index rose about 38% between 2001-2021. During the same period, food consumer prices rose about 135% and agrifood emissions rose about 23%. This shows emissions grew slower than food production.

Food price inflation also varied widely, as across all countries and years, the median was about 4% and the yearly median peaked at 12.4% in 2008. However, 22 country/years in eight countries exceeded 100%, with Venezuela being the most extreme. We kept these values because they reflect real economic crises, not errors. Since extremes can potentially distort averages and Pearson correlations, we also report the medians and Spearman correlations, which are less sensitive to outliers. The results describe patterns, and shouldn't be interpreted as proof of cause and effect. 

The relationships year-to-year were weak, as changes in food production had a small positive association with changes in emissions in the same year, with Spearman correlation = 0.14 and Pearson = 0.05. Food price inflation showed almost no association with emissions changes, with Spearman correlation = 0.05, and Pearson close to 0. Looking 1-3 years ahead didn't reveal stronger relationships, and all correlations remained weak (below 0.08).

Our results suggest short-term movements in food prices and output don't significantly inform us about short-term movements in emissions. They don't show that one causes or does not cause another, and land use, farming methods, trade, policy, and measurement differences could all matter, and our analysis does not control for them.

## Data lifecycle

We organized the project around the USGS Science Data Lifecycle Model, which has six main stages (Plan, Acquire, Process, Analyze, Preserve, Publish/Share) and three activities that run through all of them (Describe, Manage Quality, Backup & Secure).

| Stage | What we did | Where |
|---|---|---|
| Plan | Defined the research question, chose the datasets and revised the plan when the US employment design proved too small | [Project plan](previous_parts/ProjectPlan.md), [status report](previous_parts/StatusReport.md) |
| Acquire | Downloaded three datasets from World Bank Data360 and checked their SHA-256 checksums | [acquire_data.py](acquire_data.py) |
| Process | Filtered to countries, removed missing values, turned monthly prices into annual values and joined on `(iso3, year)` | [data_cleaning.py](data_cleaning.py) |
| Analyze | Calculated median trends and lagged correlations | [analysis.py](analysis.py) |
| Preserve | Committed raw and cleaned data to GitHub and archived the large price file on Box | [data/](data) |
| Publish/Share | Released the repository as a tagged GitHub release with metadata | [docs/metadata.json](docs/metadata.json) |
| Describe | Wrote a data dictionary, integration notes and Schema.org metadata | [docs/](docs) |
| Manage Quality | Checked the raw files and the joined table for accuracy, completeness, timeliness and consistency | [quality_check.py](quality_check.py) |
| Backup & Secure | Used Git version history, checksums and a second copy of the price file on Box | [acquire_data.py](acquire_data.py) |

The model was useful because it is not strictly linear. Our first analysis showed that the US-only design left just 22 rows, which sent us back to the Plan and Acquire stages.

## Storage and organization

All data is stored as plain CSV files in a tabular model: one row per observation and one column per variable. We chose CSV because the sources publish it, every tool can read it, and Git can track changes to it. The data is small enough (under 100 MB) that a relational database was not needed. The `(iso3, year)` key does the job a primary key would do in a database, and the join enforces it with `validate="one_to_one"`.

```
is477-course-project/
├── data/
│   ├── raw/         # source files exactly as downloaded, never edited
│   └── clean/       # cleaned per-source tables and the integrated table
├── results/
│   ├── quality/     # data quality report
│   └── analysis/    # tables and figures from analysis.py
├── docs/            # data dictionary, integration notes, metadata
├── previous_parts/  # earlier deliverables: project plan, status report, individual summaries
└── *.py             # one script per workflow step, plus run_all.py
```

Naming conventions:
- Raw files keep the provider's dataset code as their name (for example `FAO_EMSTOT.csv`), so each file can be traced back to its source.
- Cleaned files are named `<dataset>_clean.csv`, and the joined table is `integrated.csv`.
- Column names are lowercase with underscores and include the unit where it helps (`ghg_afs_kt`, `food_infl_pct`).
- Scripts are named after the step they perform (`acquire_data.py`, `data_cleaning.py`, `quality_check.py`, `analysis.py`), and `run_all.py` runs them in order.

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

We assessed quality twice: on the raw files before integration, and on the integrated table afterward. Both assessments cover accuracy, completeness, timeliness and consistency. The checks are run by [quality_check.py](quality_check.py), which writes [results/quality/quality_report.csv](results/quality/quality_report.csv). Join match rates are written by [data_cleaning.py](data_cleaning.py) to [data/clean/integration_report.csv](data/clean/integration_report.csv).

### Before integration

**Accuracy.** These are official statistics published by FAO and the World Bank, so we could not compare them with the real world directly. Instead we checked whether values were plausible for their definitions. Emissions and production values had no negative numbers. The price file had 7,721 negative values, but all of them were in the food price inflation indicator, where a negative value means prices fell. That is valid, so we did not treat them as errors. No file had duplicate rows for the same area, indicator and period.

**Completeness.** The emissions and production files had no missing values in the rows provided. The price file had 81 values flagged as missing (`OBS_STATUS = "O"`). Missing rows matter more than blank cells: a country or year with no row at all is invisible in a missing-value count. The files cover 237 (emissions), 243 (production) and 207 (prices) areas, so we expected some places to drop out when joining.

**Timeliness.** The sources cover different periods: emissions 1961 to 2021, the production index 1961 to 2024, and prices January 2000 to March 2026. The overlap is 2000 to 2021, so emissions set the end year and prices set the start year.

**Consistency.** All three files use the same column layout and ISO 3166-1 alpha-3 country codes. They differ in frequency (prices are monthly, the others annual), units (kilotonnes, index values and percentages) and index base years (2015 for prices, 2014 to 2016 for production). Each file also mixes countries with areas that are not countries: 48 regional and income-group totals in the production file, 5 in the emissions file (including World and former countries such as Serbia and Montenegro), and 1 in the price file (the Netherlands Antilles). Joining these would double-count countries. Finally, 5 countries are spelled differently across sources, such as "Viet Nam" and "Vietnam", or "Turkiye" and "Türkiye", so a join on country names would fail for them.

**Why integration is feasible.** All three sources share a country code and a year, overlap for 22 years, and each adds a different variable. The differences we found can each be fixed by a cleaning step: averaging monthly prices into years, filtering to country codes, and joining on codes instead of names (see [Data cleaning](#data-cleaning)).

### After integration

**Accuracy.** The price indices use 2015 as their base year, so each country's 2015 average should be close to 100. The median was 100.0, with food values from 91.7 to 109.7. We also compared the food inflation we calculated after cleaning and joining with the inflation rate FAO publishes separately. Across all 3,843 rows the median difference was 0.014 percentage points, and 98.5% of rows were within one point. We found 22 country-years with food inflation above 100% and 6 with a production index above 200. These match known crises, such as hyperinflation in Venezuela and Zimbabwe, so we kept them, but they can strongly affect averages and Pearson correlations.

**Completeness.** The integrated table has 3,843 rows for 186 countries and no missing values. Within 2001 to 2021, 79.4% of emissions rows, 94.6% of production rows and 90.6% of annual price rows found a match. Most unmatched places are small territories, such as Aruba, Bermuda and Greenland, which have no production index. Cuba, Eritrea and North Korea have no price data. 178 of the 186 countries appear in all 21 years. Our results therefore describe countries with available data, not the whole world.

**Timeliness.** Every year from 2001 to 2021 is present, with 181 to 185 countries per year. The data starts in 2001 because inflation needs a previous year. It includes the first year of the COVID-19 pandemic but not the food price increases of 2022, so it suits long-term patterns, not current conditions.

**Consistency.** Each country and year appears exactly once. The join uses `validate="one_to_one"`, so the code stops with an error if any source contains a duplicate key. Country names come from one source only, so spelling differences cannot create duplicates. Every column has one unit, documented in the [data dictionary](docs/data_dictionary.md).

### Evidence that integration succeeded

- **Every row is complete.** Each of the 3,843 rows has a value from all three sources, with no blanks.
- **The key is unique.** There are no duplicate country-years, and the code enforces this.
- **An independent check agrees.** Our inflation, calculated from the joined price index, matches FAO's published inflation for 98.5% of rows. If the join had misaligned countries or years, these would disagree.
- **Losses are explained.** The rows that did not match belong to places missing from at least one source, not to failed matches. Because we joined on codes, the 5 countries with different spellings were matched correctly.
- **Coverage is stable.** Between 181 and 185 countries appear in every year, so no year was lost or duplicated.

## Data cleaning

All cleaning is done by [data_cleaning.py](data_cleaning.py). The raw files are not edited.

| Problem found | What we did |
|---|---|
| Regional and income-group totals mixed with countries | Kept only current ISO 3166-1 country codes. This also removes former entities such as the Netherlands Antilles and Serbia and Montenegro. |
| Missing values in the price data | Removed rows marked as missing |
| Country names spelled differently across sources | Joined on country codes and took names from the emissions file only |
| Many columns not needed for analysis | Kept country code, name, indicator, period and value |
| Prices are monthly but other data is annual | Averaged each year's months |
| Some years have fewer than 12 months | Removed incomplete years |
| Inflation needs the previous year | Calculated it only when the previous year exists |
| Sources cover different years and countries | Kept only matching country-years from 2000 to 2021 |

The cleaned files are [emissions_clean.csv](data/clean/emissions_clean.csv) (12,417 rows), [fpi_clean.csv](data/clean/fpi_clean.csv) (11,396 rows) and [cpi_clean.csv](data/clean/cpi_clean.csv) (5,239 rows). The combined file is [integrated.csv](data/clean/integrated.csv) (3,843 rows).

## Findings

For the 178 countries with data in all 21 years, we set each country's 2001 value to 100 and took the median across countries for each year.

![Median country trends, 2001 to 2021](results/analysis/annual_trends.png)

By 2021, the median food production index had reached 138, the median food price index 235 and median agrifood emissions 123. In other words, food production rose about 38%, food prices about 135% and emissions about 23%. Emissions grew more slowly than production. This pattern is consistent with food systems producing more per unit of emissions, but our data cannot confirm it. The production index does not cover exactly the same activities as agrifood-system emissions, and a ratio of medians is not a measure of efficiency.

The three lines moved differently over time ([annual_trends.csv](results/analysis/annual_trends.csv)). Production rose in almost every year, by about 2% a year, until 2020, when the median index reached 140.8, then dipped slightly to 138.4 in 2021. Food prices also rose every year, but their sharpest one-year jump came in 2008, when the median index went from 128.1 to 145.4 during the global food price crisis. Emissions rose more slowly, with their largest jump in 2011 (from 110.0 to 114.6). They then stayed nearly flat until 2017 (117.4), before rising again to 122.7 in 2021. Across all country-years, the median annual change was 1.9% for production and 1.0% for emissions ([year_over_year.csv](results/analysis/year_over_year.csv)).

We then compared year-to-year changes. Using levels would mostly reflect differences in country size and long-term trends, so changes are more informative.

| Predictor | Years ahead | Pearson | Spearman | Observations |
|---|---|---|---|---|
| Food inflation | 0 | -0.005 | 0.055 | 3,657 |
| Food inflation | 1 | -0.005 | 0.041 | 3,657 |
| Food inflation | 2 | -0.002 | 0.048 | 3,472 |
| Food inflation | 3 | 0.002 | 0.077 | 3,287 |
| Production change | 0 | 0.053 | 0.139 | 3,657 |
| Production change | 1 | 0.037 | 0.066 | 3,472 |
| Production change | 2 | 0.006 | 0.044 | 3,287 |
| Production change | 3 | 0.014 | 0.060 | 3,102 |

![Lagged correlations](results/analysis/lagged_correlations.png)

The strongest relationship was between production change and emissions change in the same year, with a Spearman correlation of 0.139. This is still weak. It became smaller when emissions were measured one or more years later. Food inflation showed very little relationship with emissions changes at any lag.

The scatter plots show that most observations cluster near small changes, with a few extreme values. Spearman correlations were generally higher than Pearson correlations, which may reflect the influence of these extremes or relationships that are not linear.

![Scatter plots of annual changes](results/analysis/scatter_plots.png)

Food inflation itself varied over time. The median across countries was about 4% over the whole period and peaked at 12.4% in 2008. Extreme values make averages misleading here: the mean food inflation across all country-years was 32.6%, eight times the median, because Venezuela's food inflation reached about 75,000% in one year. This is why we report medians and Spearman correlations.

Pooled correlations across all five variables were also weak ([correlation_matrix.csv](results/analysis/correlation_matrix.csv)). Every pair of variables had a Pearson correlation between -0.05 and 0.09. For example, the correlation between a country's production index and its emissions level was -0.05. This is expected: emissions levels mostly reflect country size, while the production index only measures change relative to each country's own 2014 to 2016 average.

![Correlation heatmap](results/analysis/correlation_heatmap.png)

These results are descriptive. Each country-year is treated as one observation, so small and large countries count equally, and observations from the same country are related to each other. We did not control for income, land use, trade or policy, and we did not test statistical significance. The results do not show cause and effect.

Full outputs are in [results/analysis](results/analysis).

## Future work

The most useful next step would be to break emissions into their parts. Our emissions measure is a single total for the whole agrifood system, which includes activities on farms, changes in land use, and processes before and after farming such as transport, processing and waste. These parts respond to different forces. Production might be closely linked to farm emissions but only loosely linked to land-use change, which can swing sharply from year to year. Separating them could reveal relationships that the total hides.

A second step would be to improve how we compare countries. Our analysis gives every country-year equal weight, so a small island counts as much as China or the United States. Weighting by population or total emissions would answer a different and also useful question about global totals. Grouping countries by income level or region would show whether relationships differ between economies. The regional and income labels we removed during cleaning could be turned into a separate lookup table for this purpose.

Third, we could use stronger statistical methods. Simple correlations mix differences between countries with changes within a country. A panel model with country and year effects would help separate them and account for global events such as the 2008 food price rise or the COVID-19 pandemic. We could also test whether results change when extreme inflation values or very small countries are removed. This kind of sensitivity check would show how much our conclusions depend on a few observations.

Fourth, adding data on population, income, agricultural land, fertilizer use and trade would let us control for other explanations. These sources often use the same three-letter country codes, so our existing linkage key could be reused. Trade data would be especially helpful, because a country can consume food whose emissions are counted elsewhere.

Fifth, the analysis should be updated as new data appears. Emissions currently end in 2021, so we miss the sharp food price increases that followed. Because our workflow is scripted, adding newer data should mostly involve updating the downloads and checksums and changing the end year.

Finally, the workflow itself could be made more robust. A Snakemake workflow would rerun only the steps whose inputs changed, instead of the whole pipeline. Automated tests, run on every push with GitHub Actions, could check that the downloads still match their checksums, that the join key stays unique and that the integrated table has no missing values, so a teammate's change could not quietly break the data. We could also deposit the integrated dataset in a repository such as Zenodo, which would give it a permanent DOI and make it easier to cite and find, in line with the FAIR principles.

We also learned several lessons about data curation. Checking that datasets can answer a question should happen early. Our first design looked reasonable, but after integration it left only 22 observations for one country. Testing the join sooner would have shown this before we had built around it. We also learned that cleaning should be written as scripts from the start. Notebooks and manually uploaded files were quick to make, but left old copies, mismatched file names and steps that others could not repeat. Finally, a file with no blank values is not necessarily complete or correct. Looking at which countries disappeared during the join, and comparing our calculated inflation with published values, told us much more about quality than counting missing cells.

## Challenges

The largest challenge was changing our design late in the semester. We began with a United States study of food prices, agrifood employment and emissions. The combined table had only 22 annual rows, which limited what we could learn, and the employment data reported only the off-farm share. We replaced employment with the food production index and moved to many countries. This meant rewriting the cleaning, integration and analysis code and removing outputs from the earlier version. Our project plan and interim status report describe the earlier design.

The second challenge was that the datasets report time differently. Prices are monthly, while emissions and production are annual, so we averaged prices by year and kept only complete years, so that a few months would not stand in for a whole year. Inflation also needs two consecutive years, so we calculate it only when both exist.

A third challenge was coverage, since the sources start and end in different years and include different places. Each one also mixes countries with regional totals. We filtered by official country codes and used an inner join. This produced a table with no missing values, but it excludes some countries and territories, which limits how widely the results apply.

File size was another problem. The raw price file is over 80 MB, above our 50 MB limit for committing data. We store a copy on Box and download it with a script that checks its SHA-256 checksum.

Extreme values also required judgment. Some countries experienced very high inflation, and a few had unusually high production index values. Removing them would have made the charts neater but could have removed real events. We kept them, used medians and Spearman correlations alongside other measures, and used a symmetric log scale in the scatter plots.

Reproducibility took more work than expected. Earlier versions had a notebook that expected a different file name than the one in the repository, duplicate copies of cleaned data and no single way to run everything. We moved to separate scripts with relative paths, a run-all script and a list of package versions.

Sharing the large price file took more than one attempt. The 83 MB file was first committed directly to the repository before we noticed it was above the 50 MB limit, so we removed it from tracking and archived it on Box. The first Box links we tried opened a Box web page rather than the file itself, so a script downloading them received HTML instead of CSV data. Because our acquisition script checks each download's SHA-256 checksum, this failed loudly instead of passing bad data into the cleaning step. We switched to a direct download link and confirmed that it works without signing in to Box.

Working in parallel also created conflicts. Two of us wrote separate acquisition scripts for the same data at the same time, and several people edited the README at once. We resolved this by keeping one version of each file and pulling the latest changes before starting new work. Reorganizing the repository broke links: moving the earlier milestone files to [previous_parts](previous_parts), and deleting the scripts from the earlier design, left links in the status report pointing to files that no longer existed. We repointed those links to the status-report release, where the files are preserved. Package versions also differed between our computers, so we pinned versions in [requirements.txt](requirements.txt) and recorded the full environment in [requirements-freeze.txt](requirements-freeze.txt).

Finally, coordinating four people was difficult. We missed our original dates for cleaning and integration because of scheduling problems, and much of the final work happened close to the deadline. Starting integration earlier and agreeing on file names and responsibilities would have made this easier.

## Reproducing

Requires Python 3.12 or newer (tested with 3.13) and an internet connection.

1. `git clone https://github.com/LaurenPeng7/is477-course-project.git`
2. `cd is477-course-project`
3. `python -m venv .venv`
4. Activate it: `source .venv/bin/activate` (Mac or Linux) or `.venv\Scripts\activate` (Windows)
5. `pip install -r requirements.txt`. To get the exact package versions we tested with, including every dependency, use `pip install -r requirements-freeze.txt` instead.
6. `python run_all.py`

This runs [acquire_data.py](acquire_data.py), [data_cleaning.py](data_cleaning.py), [quality_check.py](quality_check.py) and [analysis.py](analysis.py) in order. Column definitions are in the [data dictionary](docs/data_dictionary.md), and project metadata is in [docs/metadata.json](docs/metadata.json). Code is under the [MIT License](LICENSE); data terms are in [DATA_LICENSE.md](DATA_LICENSE.md).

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

## Key files

| File | Purpose |
|---|---|
| [run_all.py](run_all.py) | Runs the whole workflow in order |
| [acquire_data.py](acquire_data.py) | Downloads the raw datasets and verifies their SHA-256 checksums |
| [data_cleaning.py](data_cleaning.py) | Cleans the three raw datasets and integrates them on `(iso3, year)` |
| [quality_check.py](quality_check.py) | Runs the data quality checks |
| [analysis.py](analysis.py) | Produces the trend, correlation and lagged-correlation results |
| [data/clean/integrated.csv](data/clean/integrated.csv) | Integrated analysis table |
| [data/clean/integration_report.csv](data/clean/integration_report.csv) | Match statistics for each source in the join |
| [results/quality/quality_report.csv](results/quality/quality_report.csv) | Data quality report |
| [results/analysis/](results/analysis) | Analysis tables and figures |
| [docs/integration.md](docs/integration.md) | Linkage key, harmonization steps, join procedure and match rates |
| [docs/data_dictionary.md](docs/data_dictionary.md) | Column definitions for the integrated table |
| [docs/metadata.json](docs/metadata.json) | Schema.org metadata |
| [requirements.txt](requirements.txt) | Packages the scripts use directly |
| [requirements-freeze.txt](requirements-freeze.txt) | `pip freeze` record of every installed package and version |
| [LICENSE](LICENSE), [DATA_LICENSE.md](DATA_LICENSE.md) | Code and data licenses |

## References

- FAO. 2026. Consumer Price Indices. Accessed through World Bank Data360, October 2026. https://data360.worldbank.org/en/dataset/FAO_CP. License: CC BY 4.0.
- FAO. 2026. Emissions Totals. Accessed through World Bank Data360, October 2026. https://data360.worldbank.org/en/dataset/FAO_EMSTOT. License: CC BY 4.0.
- World Bank. 2026. World Development Indicators: Food production index (AG.PRD.FOOD.XD). Original source: FAO. Accessed December 2026. https://data.worldbank.org/indicator/AG.PRD.FOOD.XD. License: CC BY 4.0.
- Python Software Foundation. Python. https://www.python.org
- The pandas development team. pandas 3.0.5. https://doi.org/10.5281/zenodo.3509134
- Harris, C. R., et al. (2020). Array programming with NumPy. Nature, 585, 357-362. https://doi.org/10.1038/s41586-020-2649-2
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. Computing in Science & Engineering, 9(3), 90-95. https://doi.org/10.1109/MCSE.2007.55
- pycountry 26.2.16. https://pypi.org/project/pycountry/
