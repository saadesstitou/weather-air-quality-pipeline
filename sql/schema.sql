
-- =========================================
-- DATABASE SCHEMAS
-- =========================================

CREATE SCHEMA IF NOT EXISTS ops;


-- =========================================
-- DIMENSION TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS public.dim_city (
    id_city SERIAL PRIMARY KEY,
    city VARCHAR(256) NOT NULL UNIQUE,
    longitude DOUBLE PRECISION,
    latitude DOUBLE PRECISION
);


-- =========================================
-- WEATHER FACT TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS public.fact_weather (
    id SERIAL PRIMARY KEY,
    id_city INTEGER NOT NULL REFERENCES public.dim_city(id_city),
    date_time TIMESTAMP NOT NULL,
    temperature DOUBLE PRECISION,
    humidity INTEGER,
    UNIQUE (id_city, date_time)
);


-- =========================================
-- AIR QUALITY FACT TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS public.fact_air_quality (
    id SERIAL PRIMARY KEY,
    id_city INTEGER NOT NULL REFERENCES public.dim_city(id_city),
    date_time TIMESTAMP NOT NULL,
    pm10 DOUBLE PRECISION,
    pm2_5 DOUBLE PRECISION,
    carbon_monoxide DOUBLE PRECISION,
    ozone DOUBLE PRECISION,
    nitrogen_dioxide DOUBLE PRECISION,
    UNIQUE (id_city, date_time)
);


-- =========================================
-- PIPELINE MONITORING TABLES
-- =========================================

CREATE TABLE IF NOT EXISTS ops.pipeline_runs (
    run_id SERIAL PRIMARY KEY,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP,
    status VARCHAR(20),
    weather_rows INTEGER DEFAULT 0,
    air_quality_rows INTEGER DEFAULT 0,
    rejected_rows INTEGER DEFAULT 0,
    error_message TEXT
);


CREATE TABLE IF NOT EXISTS ops.rejected_records (
    rejection_id SERIAL PRIMARY KEY,
    run_id INTEGER REFERENCES ops.pipeline_runs(run_id),
    source VARCHAR(50) NOT NULL,
    rejection_reason TEXT NOT NULL,
    rejected_data JSONB,
    rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
