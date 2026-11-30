import pandas as pd
import json
from pathlib import Path

project_path = Path(__file__).parent.parent.parent
data_path = project_path / "data" / "bronze" / "weather"

def transform_weather(cities)  :
    city_dataframes=[]
    for city in cities :
        with open(data_path/f"weather_{city}.json","r",encoding="utf-8") as f: 
            data=json.load(f)                                       #Lire les fichiers JSON correspondants depuis data/bronze/.
            data_hourly = data['hourly']                            #Extraire les données contenues dans la clé hourly.
            data_hourly['city']=city                                #Ajouter une colonne city pour identifier la ville correspondante.
            df=pd.DataFrame(data_hourly)                            #Convertir les données en DataFrames Pandas.
            city_dataframes.append(df)
    weather_df=pd.concat(city_dataframes,axis=0,ignore_index=True)                    #Fusionner les DataFrames des trois villes avec pd.concat().
    weather_df = weather_df.rename(columns={'time' : 'date_time'})  #Renommer la colonne time en date_time.
    weather_df['date_time']=pd.to_datetime(weather_df.date_time)     #Convertir date_time au type datetime.
    return weather_df                                               #Retourner le DataFrame final avec return.