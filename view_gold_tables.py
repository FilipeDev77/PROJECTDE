#!/usr/bin/env python3
import duckdb
import os

gold_dir = "data/data_gold"

print("=" * 80)
print("TABLES GOLD EXPORTÉES")
print("=" * 80)

for file in sorted(os.listdir(gold_dir)):
    if file.endswith(".parquet"):
        file_path = os.path.join(gold_dir, file)
        table_name = file.replace(".parquet", "")
        print(f"\n📊 {table_name.upper()}")
        print("-" * 80)
        
        # Lire le fichier Parquet avec DuckDB
        result = duckdb.sql(f"SELECT * FROM '{file_path}'")
        
        # Afficher les données
        print(result.df().to_string(index=False))
        print(f"\nDimensions: {result.shape[0]} lignes, {result.shape[1]} colonnes")
        print()

print("=" * 80)
