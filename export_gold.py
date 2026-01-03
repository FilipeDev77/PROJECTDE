#!/usr/bin/env python3
import duckdb
import os

# Connexion à la base dbt
db_path = "dbt_project/weather_dbt.duckdb"
conn = duckdb.connect(db_path)

# Créer le répertoire gold s'il n'existe pas
os.makedirs("data/data_gold", exist_ok=True)

# Exporter les tables gold
print("Export des tables gold...")

# Exporter weather_daily
print("Export de main_gold.weather_daily...")
conn.execute("""
    COPY (SELECT * FROM main_gold.weather_daily)
    TO 'data/data_gold/weather_daily.parquet' (FORMAT 'parquet')
""")
print("✓ weather_daily.parquet créé")

# Exporter weather_monthly
print("Export de main_gold.weather_monthly...")
conn.execute("""
    COPY (SELECT * FROM main_gold.weather_monthly)
    TO 'data/data_gold/weather_monthly.parquet' (FORMAT 'parquet')
""")
print("✓ weather_monthly.parquet créé")

# Lister les tables
print("\nTables disponibles :")
tables = conn.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'main_gold'").fetchall()
for (table_name,) in tables:
    count = conn.execute(f"SELECT COUNT(*) FROM main_gold.{table_name}").fetchone()[0]
    print(f"  - {table_name}: {count} lignes")

conn.close()
print("\nExport terminé !")
print("Fichiers créés dans data/data_gold/")
