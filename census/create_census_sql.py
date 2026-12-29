import pandas as pd
import os

csv_file = "ontario_cd_density_lookup.csv"
sql_file = "insert_census_data.sql"
 
# Verify the clean CSV exists before processing
if not os.path.exists(csv_file):
    raise FileNotFoundError(f"Could not find the clean CSV at: {os.path.abspath(csv_file)}")

print(f"Reading {csv_file}...")
df = pd.read_csv(csv_file)

print(f"Generating SQL insert statements into {sql_file}...")
with open(sql_file, "w", encoding="utf-8") as f:
    
    # 1. Write the schema definition with native PostgreSQL UUID generation
    f.write("CREATE EXTENSION IF NOT EXISTS \"uuid-ossp\";\n\n")
    
    f.write("CREATE TABLE IF NOT EXISTS dev.census_districts (\n")
    f.write("    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),\n")
    f.write("    \"CDUID\" VARCHAR(4) NOT NULL UNIQUE,\n")
    f.write("    \"CDNAME\" VARCHAR(255) NOT NULL,\n")
    f.write("    population_2021 INT,\n")
    f.write("    land_area_sqkm NUMERIC(10, 2),\n")
    f.write("    pop_density_per_sqkm NUMERIC(10, 2)\n")
    f.write(");\n\n")
    
    f.write("-- Population data inserts\n")
    
    # 2. Loop through the rows and append simple INSERT blocks
    for _, row in df.iterrows():
        # Handle string column syntax safely (escapes apostrophes like Prince Edward County)
        cdname_escaped = str(row['CDNAME']).replace("'", "''")
        
        # Zero-pad the CDUID string to preserve standard 4-digit codes (e.g., '3501')
        cduid = str(int(row['CDUID'])).zfill(4)
        
        # Evaluate cell values safely, ensuring empty markers map directly to SQL NULL
        pop = "NULL" if pd.isna(row['population_2021']) else int(row['population_2021'])
        area = "NULL" if pd.isna(row['land_area_sqkm']) else round(float(row['land_area_sqkm']), 2)
        density = "NULL" if pd.isna(row['pop_density_per_sqkm']) else round(float(row['pop_density_per_sqkm']), 2)
        
        insert_stmt = f"INSERT INTO dev.census_districts (\"CDUID\", \"CDNAME\", population_2021, land_area_sqkm, pop_density_per_sqkm) VALUES ('{cduid}', '{cdname_escaped}', {pop}, {area}, {density});\n"
        f.write(insert_stmt)

print("Operation complete! Your SQL script is ready to run.")
