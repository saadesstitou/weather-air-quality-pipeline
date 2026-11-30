import pandas as pd
from src.utils.database import engine


def prepare_weather(df_valid) :
    cities_df = pd.read_sql("SELECT id_city, city FROM dim_city",con=engine)
    combined_df=pd.merge(df_valid,cities_df,on='city' , how='left')
    combined_df.drop(columns='city',inplace=True)
    combined_df=combined_df.rename(columns={'temperature_2m' : 'temperature' , 'relative_humidity_2m' : 'humidity' })
    return combined_df


def prepare_air_quality(df_valid) :
    cities_df = pd.read_sql("SELECT id_city, city FROM dim_city",con=engine)
    combined_df=pd.merge(df_valid,cities_df,on='city' , how='left')
    combined_df.drop(columns='city',inplace=True)
    return combined_df