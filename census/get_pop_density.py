
'''
 
GET_POP_DENSITY.PY

Use this script to:
    - read in the 98-401-X2021004_English_CSV_data.csv obtained from Canadian Census
    - filter through it to keep only Ontario records, and only required subset of fields
    - output the result to ontario_cd_density_lookup.csv

    NOTE: 98-401-X2021004_English_CSV_data.csv is too large to commit to GitHub, so it has been zipped, 
          you must first extract that file before running this Python code.

'''

import pandas as pd

# 1. Load the bulk Statistics Canada Census Profile CSV
# Note: Specify encoding='utf-8' or 'latin1' depending on your OS/StatCan export version
file_path = "./98-401-X2021004_English_CSV_data.csv"
df = pd.read_csv(file_path, encoding='latin1', low_memory=False)

# 2. Convert ALT_GEO_CODE to string and filter for Ontario (starts with '35')
df['ALT_GEO_CODE'] = df['ALT_GEO_CODE'].astype(str)
df_ontario = df[df['ALT_GEO_CODE'].str.startswith('35')].copy()

# 3. Define the exact target rows we want to extract
# StatCan text matches vary slightly; these cover the standard 2021 profile string mappings
target_characteristics = [
    "Population, 2021",
    "Land area in square kilometres",
    "Population density per square kilometre"
]

# Filter down the rows to just these three metrics
df_metrics = df_ontario[df_ontario['CHARACTERISTIC_NAME'].isin(target_characteristics)]

# 4. Pivot the stacked rows into clean, distinct columns
# Adjust 'C1_COUNT_TOTAL' if your file uses a different column name for total values
df_final = df_metrics.pivot(
    index=['ALT_GEO_CODE', 'GEO_NAME'], 
    columns='CHARACTERISTIC_NAME', 
    values='C1_COUNT_TOTAL'
).reset_index()

# 5. Clean up column names for easier data operations/joining
df_final.columns.name = None  # Remove pivot metadata name
df_final = df_final.rename(columns={
    'ALT_GEO_CODE': 'CDUID',
    'GEO_NAME': 'CDNAME',
    'Population, 2021': 'population_2021',
    'Land area in square kilometres': 'land_area_sqkm',
    'Population density per square kilometre': 'pop_density_per_sqkm'
})

# 6. Fallback step: If the file only gave you population & area, calculate density manually
if 'pop_density_per_sqkm' not in df_final.columns or df_final['pop_density_per_sqkm'].isna().all():
    df_final['pop_density_per_sqkm'] = df_final['population_2021'] / df_final['land_area_sqkm']

# 7. Save your clean, ready-to-join Ontario lookup file
df_final.to_csv("ontario_cd_density_lookup.csv", index=False)
print("File successfully processed! Preview:")
print(df_final.head())
