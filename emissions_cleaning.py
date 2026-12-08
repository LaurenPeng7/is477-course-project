from pathlib import Path
import pandas as pd

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / 'data' / 'raw' / 'FAO_EMSTOT.csv')
print('Raw shape:', df.shape)
print('Missing cells:', df.isna().sum().sum())
print('Duplicate rows:', df.duplicated().sum())
# Preserve the aggregate classification used in the existing cleaned file.
aggregate_codes = {'NAC', 'SAS', 'WLD'}
df['IS_AGGREGATE'] = df['REF_AREA'].isin(aggregate_codes).map({True: 'Y', False: 'N'})
print('Aggregate counts:', df['IS_AGGREGATE'].value_counts().to_dict())
df.to_csv(folder / 'FAO_EMSTOT_cleaned.csv', index=False)
