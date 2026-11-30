import pandas as pd
import json
from pathlib import Path


def validate_weather(df):
    #definition des règles de validation
    null_mask = df.isnull().any(axis=1)
    duplicated_rows_mask = df.duplicated()
    temp_mask = ( (df['temperature_2m'] < -25) | (df['temperature_2m'] > 55))
    humidity_mask = ( (df['relative_humidity_2m'] < 0) | (df['relative_humidity_2m'] > 100) )
    unicity_mask = df.duplicated(subset=['city', 'date_time'])

    # Combinaison des règles
    invalid_mask = (null_mask | duplicated_rows_mask | temp_mask | humidity_mask | unicity_mask)

    # Séparation des données
    valid_df = df.loc[~invalid_mask].copy()
    rejected_df = df.loc[invalid_mask].copy()

    # Identification des raisons de rejet
    rejection_reasons = []
    for index in rejected_df.index:
        reasons = []

        if null_mask.loc[index]:
            reasons.append('null value')

        if duplicated_rows_mask.loc[index]:
            reasons.append('duplicated')

        if temp_mask.loc[index]:
            reasons.append('invalid temperature')

        if humidity_mask.loc[index]:
            reasons.append('invalid humidity')

        if unicity_mask.loc[index]:
            reasons.append('duplicate (city, date_time)')

        rejection_reasons.append(reasons)

    rejected_df['rejection_reason'] = rejection_reasons

    return valid_df, rejected_df



def validate_air_quality(df) :
    #definition des règles de validation
    null_mask = df.isnull().any(axis=1)
    duplicated_rows_mask = df.duplicated()
    pm10_mask = ( (df['pm10'] < 0) | (df['pm10'] > 2000) ) #μg/m³
    pm2_5_mask = ( (df['pm2_5'] < 0) | (df['pm2_5'] > 1000) | (df['pm2_5'] > df['pm10']) ) #μg/m³
    co_mask = ( (df['carbon_monoxide'] < 0) | (df['carbon_monoxide'] > 50000) ) #μg/m³
    no2_mask = ( (df['nitrogen_dioxide'] < 0) | (df['nitrogen_dioxide'] > 1000) ) #μg/m³
    ozone_mask = ( (df['ozone'] < 0) | (df['ozone'] > 600) ) #μg/m³
    unicity_mask = df.duplicated(subset=['city', 'date_time'])

    # Combinaison des règles
    invalid_mask = (null_mask | duplicated_rows_mask | pm10_mask | pm2_5_mask | co_mask | no2_mask | ozone_mask |unicity_mask)

    # Séparation des données
    valid_df = df.loc[~invalid_mask].copy()
    rejected_df = df.loc[invalid_mask].copy()


 # Identification des raisons de rejet
    rejection_reasons = []
    for index in rejected_df.index:
        reasons = []

        if null_mask.loc[index]:
            reasons.append('null value')

        if duplicated_rows_mask.loc[index]:
            reasons.append('duplicated')

        if pm10_mask.loc[index]:
            reasons.append('invalid pm10')

        if pm2_5_mask.loc[index]:
            reasons.append('invalid pm2_5')

        if co_mask.loc[index]:
            reasons.append('invalid carbone monoxide ')

        if no2_mask.loc[index]:
            reasons.append('invalid nitrogene dioxide ')

        if ozone_mask.loc[index]:
            reasons.append('invalid ozone')

        if unicity_mask.loc[index]:
            reasons.append('duplicate (city, date_time)')

        rejection_reasons.append(reasons)

    rejected_df['rejection_reason'] = rejection_reasons


    return valid_df, rejected_df