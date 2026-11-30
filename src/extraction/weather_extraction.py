import requests
import json
from pathlib import Path
file_path = Path(__file__)
project_path = file_path.parent.parent.parent
data_path = project_path / "data" / "bronze" / "weather"
data_path.mkdir(parents=True, exist_ok=True)



def extract_weather(d,longitude,latitude) :
    cities={}
    for i,j,k in zip(longitude,latitude,d) :
        url = 'https://api.open-meteo.com/v1/forecast'
        params={'longitude':i,'latitude':j,'hourly':['temperature_2m','relative_humidity_2m']}
        try :
            
            response = requests.get(url,params = params ,timeout=10)
            response.raise_for_status()
            cities[k] = response.json()
            with open(data_path/f"weather_{k}.json",'w',encoding = 'utf-8') as f :
                json.dump(cities[k],f,indent=2)


        except requests.exceptions.Timeout as error:
            raise RuntimeError(f"Weather extraction failed for {k}: Timeout error") from error

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError(f"Weather extraction failed for {k}: Connection error") from error

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(f"Weather extraction failed for {k}: HTTP error") from error

        except requests.exceptions.TooManyRedirects as error:
            raise RuntimeError(f"Weather extraction failed for {k}: Too many redirects") from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Weather extraction failed for {k}: Other Requests error") from error