{{ config(
    materialized='table',
    meta={'owner': 'data_eng'}
) }}

-- Agrégation par ville et date
SELECT 
    date,
    ville,
    ROUND(AVG(temp_C), 2) as temp_moy_C,
    ROUND(AVG(humidite_pct), 1) as humidite_moy_pct,
    ROUND(AVG(vent_kmh), 1) as vent_moy_kmh,
    ROUND(SUM(precip_mm), 1) as precip_tot_mm,
    COUNT(*) as nb_mesures
FROM {{ ref('stg_weather') }}
GROUP BY date, ville
ORDER BY date, ville
