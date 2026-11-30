from src.utils.database import engine
from datetime import datetime
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import Table , MetaData , update
import json


#run_id = start_pipeline_run() -->     #returning run_id
def start_pipeline_run() :
    metadata=MetaData()
    pipeline=Table('pipeline_runs', metadata ,schema = 'ops' ,autoload_with=engine)
    start_time=datetime.now()
    status = 'running'

    query=insert(pipeline).values(
        {
            'start_time' : start_time,
            'status' : status
        })
    query=query.returning(pipeline.c.run_id)

    with engine.begin() as conn:
        result=conn.execute(query)
        return result.scalar_one()


def finish_pipeline_run(
    run_id,
    status,
    weather_rows=0,
    air_quality_rows=0,
    rejected_rows=0,
    error_message=None
):
    metadata = MetaData()

    pipeline = Table(
        'pipeline_runs',
        metadata,
        schema='ops',
        autoload_with=engine
    )

    query = update(pipeline).where(
        pipeline.c.run_id == run_id
    ).values(
        end_time=datetime.now(),
        status=status,
        weather_rows=weather_rows,
        air_quality_rows=air_quality_rows,
        rejected_rows=rejected_rows,
        error_message=error_message
    )

    with engine.begin() as conn:
        conn.execute(query)



def log_rejected_records(run_id, source, rejected_df):

    if rejected_df.empty:
        return

    metadata = MetaData()
    rejected_table = Table(
        'rejected_records',
        metadata,
        schema='ops',
        autoload_with=engine
    )

    records = []

    for _, row in rejected_df.iterrows():

        rejection_reason = ', '.join(row['rejection_reason'])

        rejected_data = json.loads(
            row.drop(labels='rejection_reason').to_json(date_format='iso')
        )

        records.append({
            'run_id': run_id,
            'source': source,
            'rejection_reason': rejection_reason,
            'rejected_data': rejected_data
        })

    query = insert(rejected_table).values(records)

    with engine.begin() as conn:
        conn.execute(query)
