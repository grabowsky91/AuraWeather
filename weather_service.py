import requests
from config import API_KEY, CITY, UNITS, LANGUAGE

class WeatherEngine:
    def __init__(self):
        self.base_url = "https://api.openweathermap.org/data/2.5/forecast"

    def get_data(self):
        params = {
            'q': CITY,
            'appid': API_KEY,
            'units': UNITS,
            'lang': LANGUAGE
        }
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching weather: {e}")
            return None

    def parse_forecast(self, data):
        # Извлекаем текущую погоду и прогноз с шагом
        current = data['list'][0]
        forecast = data['list'][1:5] # Следующие замеры (каждые 3 часа в бесплатном API)
        
        return {
            "temp": round(current['main']['temp']),
            "wind_speed": current['wind']['speed'],
            "wind_deg": current['wind']['deg'],
            "condition": current['weather'][0]['main'].lower(),
            "description": current['weather'][0]['description'],
            "future": [
                {"time": f[11:16], "temp": round(f['main']['temp'])} 
                for f in [item['dt_txt'] for item in forecast]
            ]
        }