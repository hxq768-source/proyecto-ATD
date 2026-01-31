import requests
import csv
from datetime import datetime


# CONFIGURACIÓN


LASTFM_API_KEY = "9adec62e0715533be7e25e9f013188a4"
WEATHER_API_KEY = "919a7a9bd6c1107150ab123293e158ae"

LASTFM_URL = "https://ws.audioscrobbler.com/2.0/"
#CITY = "Shanghai"
#CITY = "Beijing"
#CITY = "London"
CITY = "Tokyo"


# FUNCIONES LAST.FM


def get_top_tracks(limit=10):
    params = {
        "method": "chart.gettoptracks",
        "api_key": LASTFM_API_KEY,
        "format": "json",
        "limit": limit
    }
    r = requests.get(LASTFM_URL, params=params)
    data = r.json()
    print(data)  
    if 'tracks' in data:
        return data['tracks']['track']
    else:
        print("Error: no se encontró 'tracks'")
        return []


def get_tags(artist, track):
    params = {
        "method": "track.gettoptags",
        "artist": artist,
        "track": track,
        "api_key": LASTFM_API_KEY,
        "format": "json"
    }
    r = requests.get(LASTFM_URL, params=params)
    try:
        return [t['name'] for t in r.json()['toptags']['tag']]
    except:
        return []


# FUNCIÓN CLIMA


def get_weather(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
    )
    r = requests.get(url)
    data = r.json()

    lluvia = "rain" in data
    temperatura = data["main"]["temp"]
    estado = data["weather"][0]["description"]

    return lluvia, temperatura, estado


# PROGRAMA PRINCIPAL


tracks = get_top_tracks(limit=100)
lluvia, temperatura, estado = get_weather(CITY)
fecha = datetime.now().strftime("%Y-%m-%d")

with open("music_weather_data_tokyo_11.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "fecha",
        "ciudad",
        "track",
        "artist",
        "tags",
        "lluvia",
        "temperatura",
        "estado_clima"
    ])

    for t in tracks:
        name = t["name"]
        artist = t["artist"]["name"]
        tags = get_tags(artist, name)

        writer.writerow([
            fecha,
            CITY,
            name,
            artist,
            ",".join(tags),
            lluvia,
            temperatura,
            estado
        ])

print("Finalizado")
