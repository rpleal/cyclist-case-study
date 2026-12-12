# 1. Import the libraries
import pathlib

import pandas as pd

# 2. Set the folder paths using pathlib
base_dir = pathlib.Path(__file__).parent.resolve()
raw_data_dir = base_dir / 'Dados' / 'Brutos'
proces_data_dir = base_dir / 'Dados' / 'Processados'

# 3. Find CSV files in the Raw Data folder
# Using glob to get all .csv files
csv_files = list(raw_data_dir.glob('*.csv'))

# 4. Group all files into the same DataFrame
df_list = []

for file in csv_files:
    # Reads the file and converts to datetime
    df = pd.read_csv(file, parse_dates=['started_at', 'ended_at'])
    df_list.append(df)

# Group all DataFrames into a single one
cycle_raw = pd.concat(df_list, ignore_index=True)

# 5. Remove rows with missing data
cycle_raw2 = cycle_raw.dropna()

# 6. Creating Attributes for Analysis

# Duration of trips
cycle_raw2['ride_length'] = (cycle_raw2['ended_at'] - cycle_raw2['started_at']).dt.total_seconds() / 60

# Day of the week (1 = Sunday, 7 = Saturday)
cycle_raw2['day_of_week'] = (cycle_raw2['started_at'].dt.day_of_week + 1) % 7 + 1
cycle_raw2['day_name'] = cycle_raw2['started_at'].dt.day_name() # Cria a coluna com o nome (Monday, Tuesday...)

# Add Month and Year
cycle_raw2['month'] = cycle_raw2['started_at'].dt.month
cycle_raw2['year'] = cycle_raw2['started_at'].dt.year

# Explore the distribution of ride_length
print(cycle_raw2['ride_length'].describe().to_string(float_format=lambda x: f"{x:.2f}"))

# Explore the distribution of ride_length BY USER TYPE
stats = (
    cycle_raw2
    .groupby('member_casual')['ride_length']
    .agg(
        total='count',
        media='mean',
        mediana='median',
        p95=lambda s: s.quantile(0.95),
        p99=lambda s: s.quantile(0.99),
        p995=lambda s: s.quantile(0.995),
        maximo='max',
    )
)

print(stats.to_string(float_format=lambda x: f"{x:.2f}"))

# 7. Remove anomalies
clean = cycle_raw2[
    (cycle_raw2['ride_length'] > 1) &
    (cycle_raw2['ride_length'] <= 150)
].copy()

# 8. Save clean spreadsheet
output = proces_data_dir / 'clean.csv'
clean.to_csv(output, index=False)
