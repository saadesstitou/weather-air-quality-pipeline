
-- =========================================
-- GOLD LAYER
-- =========================================

CREATE SCHEMA IF NOT EXISTS gold;


-- =========================================
-- VIEW 1: WEATHER + AIR QUALITY
-- =========================================

CREATE OR REPLACE VIEW gold.v_weather_air_quality AS
SELECT
    COALESCE(w.id_city, a.id_city) AS id_city,
    c.city,
    COALESCE(w.date_time, a.date_time) AS date_time,
    w.temperature,
    w.humidity,
    a.pm10,
    a.pm2_5,
    a.carbon_monoxide,
    a.nitrogen_dioxide,
    a.ozone
FROM public.fact_weather w
FULL OUTER JOIN public.fact_air_quality a
    ON w.id_city = a.id_city
    AND w.date_time = a.date_time
JOIN public.dim_city c
    ON c.id_city = COALESCE(w.id_city, a.id_city);


-- =========================================
-- VIEW 2: DAILY CITY SUMMARY
-- =========================================

CREATE OR REPLACE VIEW gold.v_daily_city_summary AS
SELECT
    city,
    DATE(date_time) AS day,
    AVG(temperature) AS avg_temperature,
    MAX(temperature) AS max_temperature,
    AVG(humidity) AS avg_humidity,
    AVG(pm2_5) AS avg_pm2_5,
    AVG(pm10) AS avg_pm10
FROM gold.v_weather_air_quality
GROUP BY city, DATE(date_time);
