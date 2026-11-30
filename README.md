# Weather & Air Quality Data Pipeline

## Overview

An end-to-end Data Engineering project that collects, processes, validates, and stores weather and air quality data from the [Open-Meteo APIs](https://open-meteo.com/).

The pipeline covers three Moroccan cities:
- Rabat
- Casablanca
- Marrakech

The project is designed to demonstrate a complete ETL workflow, from data extraction to structured storage and data consumption.

## Architecture

The project follows a layered data processing approach:

1. **Bronze Layer:** Stores raw API responses in JSON files.
2. **Transformation Layer:** Converts raw JSON data into structured Pandas DataFrames.
3. **Data Quality Layer:** Validates records and separates valid data from rejected records.
4. **Loading Layer:** Loads validated data into PostgreSQL using UPSERT operations.
5. **Monitoring Layer:** Tracks pipeline executions, processing statistics, errors, and rejected records.
6. **Gold Layer:** Provides SQL Views combining and aggregating weather and air quality data.

## Data Sources

The project uses two APIs provided by Open-Meteo:

- **Weather API:** Temperature and relative humidity.
- **Air Quality API:** PM10, PM2.5, carbon monoxide, nitrogen dioxide, and ozone.

## Technologies Used

- **Python:** Main programming language.
- **Pandas:** Data transformation and processing.
- **Requests:** API communication.
- **PostgreSQL:** Relational database.
- **SQLAlchemy:** Database interaction and UPSERT operations.
- **SQL:** Schema creation, data management, and analytical views.
- **Jupyter Notebook:** Data exploration and development.

## Pipeline Workflow

The pipeline executes the following steps:

1. Extract weather and air quality data from Open-Meteo APIs.
2. Save raw API responses as JSON files in the Bronze layer.
3. Transform JSON data into structured DataFrames.
4. Apply data quality validation rules.
5. Separate valid records from rejected records.
6. Prepare validated data for database loading.
7. Load data into PostgreSQL using UPSERT operations to avoid duplicate records.
8. Log pipeline execution details and rejected records.
9. Generate Gold Layer SQL Views for combined and aggregated data.

## Database Design

The PostgreSQL database contains the following main tables:

| Table | Description |
|---|---|
| `dim_city` | Stores city information and geographical coordinates. |
| `fact_weather` | Stores weather measurements. |
| `fact_air_quality` | Stores air quality measurements. |
| `ops.pipeline_runs` | Tracks pipeline executions and their statuses. |
| `ops.rejected_records` | Stores rejected records and validation reasons. |

### Gold Layer Views

| View | Description |
|---|---|
| `gold.v_weather_air_quality` | Combines weather and air quality measurements by city and timestamp. |
| `gold.v_daily_city_summary` | Provides daily aggregated measurements for each city. |

## Project Structure

```text
weather-air-quality-pipeline/
│
├── .vscode/
├── notebooks/
├── sql/
│   ├── schema.sql
│   ├── seed.sql
│   ├── gold_views.sql
│   └── queries.sql
│
├── src/
│   ├── extraction/
│   ├── loading/
│   ├── transformation/
│   ├── utils/
│   └── main.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Configuration

### 1. Clone the repository

```bash
git clone https://github.com/saadesstitou/weather-air-quality-pipeline.git
cd weather-air-quality-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```


### 4. Configure environment variables

Create a `.env` file in the project root directory:

```env
DB_HOST=localhost
DB_PORT=5433
DB_NAME=weather_air_quality_db
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
```

### 5. Set up the database

Create a PostgreSQL database.

Execute the SQL files in the following order:

1. `sql/schema.sql` — Creates the database schemas and tables.
2. `sql/seed.sql` — Inserts the initial city records.
3. `sql/gold_views.sql` — Creates the Gold Layer views.

## Running the Pipeline

Run the main pipeline from the project root:

```bash
python -m src.main
```

## Future Improvements

- Automate pipeline execution with a scheduling tool.
- Add more cities and data sources.
- Improve pipeline monitoring and observability.
- Containerize the application using Docker.

## Data Source

[Open-Meteo](https://open-meteo.com/) — Weather and Air Quality APIs.
