# Data licenses

This repository redistributes and derives data from the sources below. The code in this repository is licensed separately under the [MIT License](LICENSE).

## Source data

| File | Provider | License | Notes |
|---|---|---|---|
| `data/raw/FAO_EMSTOT.csv` | Food and Agriculture Organization of the United Nations (FAO), via World Bank Data360 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Also subject to the [FAO database terms of use](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) |
| `data/raw/WB_WDI_AG_PRD_FOOD_XD.csv` | World Bank, World Development Indicators (original source: FAO) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | |
| `data/raw/FAO_CP.csv` (not committed; downloaded by `acquire_data.py`) | FAO, via World Bank Data360 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Also subject to the FAO database terms of use. Archived on Box because it exceeds 50 MB |

## Derived data

The files in `data/clean/` and `results/` are derived from the source data above. We changed the source data by filtering it to countries, removing missing values, averaging monthly prices into annual values, calculating inflation and joining the three sources. Those derived files are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Anyone reusing them should credit both this project and the original providers (FAO and the World Bank), as listed in the References section of the [README](README.md).

The providers do not endorse this project or its findings.
