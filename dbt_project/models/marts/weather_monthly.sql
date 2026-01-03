{{ config(
    materialized='table',
    meta={'owner': 'data_eng'}
) }}

-- Statistiques mensuelles par ville
SELECT 
    ville,
    strftime('%Y-%m', date) as mois,
    ROUND(AVG(temp_C), 2) as temp_moy_mensuelle_C,
    MIN(temp_C) as temp_min_C,
    MAX(temp_C) as temp_max_C,
    ROUND(AVG(humidite_pct), 1) as humidite_moy_pct,
    ROUND(SUM(precip_mm), 1) as precip_mois_mm,
    COUNT(*) as nb_jours
FROM {{ ref('stg_weather') }}
GROUP BY ville, strftime('%Y-%m', date)
ORDER BY mois DESC, ville
