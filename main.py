import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def obtine_vremea(oras):

    url = "https://api.openweathermap.org/data/2.5/weather"

    parametri = {
        "q": oras,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ro"
    }

    raspuns = requests.get(url, params=parametri, timeout=15)

    raspuns.raise_for_status()

    date = raspuns.json()

    temperatura = date["main"]["temp"]
    umiditate = date["main"]["humidity"]
    descriere = date["weather"][0]["description"]
    viteza_vant = date["wind"]["speed"]

    return temperatura, umiditate, descriere, viteza_vant