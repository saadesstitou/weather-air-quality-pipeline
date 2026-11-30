
-- =========================================
-- DATABASE VERIFICATION QUERIES
-- =========================================

-- 1. Check all application tables
SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_schema NOT IN ('pg_catalog', 'information_schema')
ORDER BY table_schema, table_name;


-- 2. Check cities
SELECT *
FROM public.dim_city;


-- 3. Check weather records
SELECT *
FROM public.fact_weather
LIMIT 5;


-- 4. Check air quality records
SELECT *
FROM public.fact_air_quality
LIMIT 5;


-- 5. Count records in fact tables
SELECT 'fact_weather' AS table_name, COUNT(*) AS total_rows
FROM public.fact_weather
UNION ALL
SELECT 'fact_air_quality', COUNT(*)
FROM public.fact_air_quality;


-- 6. Check latest pipeline run
SELECT
    run_id,
    status,
    weather_rows,
    air_quality_rows,
    rejected_rows,
    error_message,
    start_time,
    end_time
FROM ops.pipeline_runs
ORDER BY run_id DESC
LIMIT 1;


-- 7. Check recent pipeline runs
SELECT *
FROM ops.pipeline_runs
ORDER BY run_id DESC
LIMIT 3;


-- 8. Check rejected records
SELECT *
FROM ops.rejected_records
ORDER BY rejection_id DESC;


-- 9. Check combined Gold view
SELECT *
FROM gold.v_weather_air_quality
ORDER BY city, date_time
LIMIT 20;


-- 10. Check daily city summary
SELECT *
FROM gold.v_daily_city_summary
ORDER BY city, day;
