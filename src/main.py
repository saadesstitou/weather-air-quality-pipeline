
from src.extraction import weather_extraction, air_quality_extraction
from src.transformation import weather_transformation, air_quality_transformation
from src.transformation import data_quality
from src.loading import data_preparation, data_loading
from src.loading.pipeline_logger import (
    start_pipeline_run,
    finish_pipeline_run,
    log_rejected_records
)

def run_pipeline():

    run_id = start_pipeline_run()

    weather_rows = 0
    air_quality_rows = 0

    try:
        # Cities configuration
        cities = ['RABAT', 'CASABLANCA', 'MARRAKECH']
        longitude = [-6.8326, -7.5898, -7.9811]
        latitude = [34.0132, 33.5731, 31.6295]

        # 1. Extraction
        weather_extraction.extract_weather(cities, longitude, latitude)
        air_quality_extraction.extract_air_quality(cities, longitude, latitude)

        # 2. Transformation
        weather_df = weather_transformation.transform_weather(cities)
        air_quality_df = air_quality_transformation.transform_air_quality(cities)

        # 3. Data Quality Validation
        valid_weather, rejected_weather = data_quality.validate_weather(weather_df)
        valid_air_quality, rejected_air_quality = data_quality.validate_air_quality(air_quality_df)

        # 4. Data Preparation
        prepared_weather = data_preparation.prepare_weather(valid_weather)
        prepared_air_quality = data_preparation.prepare_air_quality(valid_air_quality)

        # 5. Loading
        data_loading.load_weather(prepared_weather)
        weather_rows = len(prepared_weather)
        data_loading.load_air_quality(prepared_air_quality)
        air_quality_rows = len(prepared_air_quality)

        # 6. Logging rejected records
        log_rejected_records(run_id, 'weather', rejected_weather)
        log_rejected_records(run_id, 'air_quality', rejected_air_quality)

        # 7. Finish pipeline
        finish_pipeline_run(
            run_id=run_id,
            status='success',
            weather_rows=len(prepared_weather),
            air_quality_rows=len(prepared_air_quality),
            rejected_rows=len(rejected_weather) + len(rejected_air_quality)
        )

    except Exception as error:
        finish_pipeline_run(
            run_id=run_id,
            status='failed',
            weather_rows=weather_rows,
            air_quality_rows=air_quality_rows,
            error_message=str(error)
        )
        raise


if __name__ == "__main__":
    run_pipeline()
