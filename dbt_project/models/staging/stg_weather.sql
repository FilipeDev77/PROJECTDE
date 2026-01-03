{{ config(
    materialized='view',
    meta={'owner': 'data_eng'}
) }}

-- Lire le fichier Parquet depuis silver avec DuckDB
WITH raw_weather AS (
    SELECT 
        date,
        ville,
        temp_C,
        humidite_pct,
        vent_kmh,
        precip_mm
    FROM read_parquet('../data/data_silver/weather.parquet/**/*.parquet')
)

SELECT * FROM raw_weather
