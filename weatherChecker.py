import sys
import datetime
import requests
import json
import os

PLIK = "pogoda_cache.json"


class WeatherForecast:
    def __init__(self):
        self.cache = {}
        if os.path.exists(PLIK):
            with open(PLIK) as f:
                self.cache = json.load(f)

    def __getitem__(self, data):
        if data in self.cache:
            return self.cache[data]
        
        latitude = 52.23
        longitude = 21.01
        url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=rain&daily=rain_sum&timezone=Europe%2FLondon&start_date={data}&end_date={data}"
        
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
        
        self.cache[data] = wynik
        with open(PLIK, "w") as f:
            json.dump(self.cache, f)
        
        return wynik

    def __setitem__(self, data, wartosc):
        self.cache[data] = wartosc
        with open(PLIK, "w") as f:
            json.dump(self.cache, f)

    def __iter__(self):
        return iter(self.cache.keys())

    def items(self):
        return iter(self.cache.items())


prognoza = WeatherForecast()

data_input = input("Podaj datę (YYYY-mm-dd) lub zostaw puste dla jutra: ")

if data_input.strip() == "":
    jutro = datetime.date.today() + datetime.timedelta(days=1)
    searched_date = jutro.strftime("%Y-%m-%d")
else:
    searched_date = data_input.strip()

wynik = prognoza[searched_date]

print(wynik)
