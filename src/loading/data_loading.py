import pandas as pd
import sqlalchemy.dialects.postgresql
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import MetaData, Table


from src.utils.database import engine

def load_weather(df_prepared) :
    metadata = MetaData()                                                                               #MetaData() : كتنشئ container للمعلومات المتعلقة بجداول قاعدة البيانات.
    fact_weather = Table('fact_weather', metadata, autoload_with=engine)                                #Table() : كتمثل جدول PostgreSQL داخل Python. \\\
                                                                                                        #- autoload_with=engine : كتخلي SQLAlchemy يقرأ بنية الجدول مباشرة من PostgreSQL.
    stmt = insert(fact_weather).values(df_prepared.to_dict(orient='records'))                           #to_dict() ayrdo list dles dictonnaires kola dict kimtl row blcolumns f lkey bsbab orient='records'

    stmt = stmt.on_conflict_do_update(
            index_elements=['id_city', 'date_time'],
            set_={
                'temperature': stmt.excluded.temperature,
                'humidity': stmt.excluded.humidity})
    with engine.begin() as conn:
        conn.execute(stmt)



#df_prepared.to_sql(name='fact_weather',con=engine,if_exists='append',index=False)

def load_air_quality(df_prepared) :
    #df_prepared.to_sql(name='fact_air_quality',con=engine,if_exists='append',index=False)
    metadata = MetaData()                                                          
    fact_air_quality = Table('fact_air_quality', metadata, autoload_with=engine)                              
                                                                                                        
    stmt = insert(fact_air_quality).values(df_prepared.to_dict(orient='records'))                         
    
    stmt = stmt.on_conflict_do_update(
        index_elements=['id_city', 'date_time'],
        set_={
            'pm10' : stmt.excluded.pm10,
            'pm2_5' :stmt.excluded.pm2_5,
            'carbon_monoxide' : stmt.excluded.carbon_monoxide,
            'ozone' : stmt.excluded.ozone,
            'nitrogen_dioxide' : stmt.excluded.nitrogen_dioxide})
    with engine.begin() as conn:
        conn.execute(stmt)