import sys
import datetime
import requests
import json
import os

PLIK = "pogoda_cache.json"

if os.path.exists(PLIK):
    with open(PLIK) as f:
        cache = json.load(f)
else:
    cache = {}

data_input = input("Podaj datę (YYYY-mm-dd) lub zostaw puste dla jutra: ")

if data_input.strip() == "":
    jutro = datetime.date.today() + datetime.timedelta(days=1)
    searched_date = jutro.strftime("%Y-%m-%d")
else:
    searched_date = data_input.strip()

if searched_date in cache:
    wynik = cache[searched_date]
else:
    latitude = 52.23
    longitude = 21.01
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=rain&daily=rain_sum&timezone=Europe%2FLondon&start_date={searched_date}&end_date={searched_date}"

    try:
        response = requests.get(url)
        dane = response.json()
        rain_sum = dane.get("daily", {}).get("rain_sum", [None])[0]

        if rain_sum is None or rain_sum < 0:
            wynik = "Nie wiem"
        elif rain_sum > 0.0:
            wynik = "Będzie padać"
        else:
            wynik = "Nie będzie padać"
    except:
        wynik = "Nie wiem"

    cache[searched_date] = wynik

    with open(PLIK, "w") as f:
        json.dump(cache, f)

print(wynik)