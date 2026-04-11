import requests

KELVIN = 273.15

def get_weather(city, KEY):
    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}&lang=fr")
    return response.json()


def format_weather(data):
    feels_like = round(data['main']['feels_like'] - KELVIN, 1)
    temp = round(data['main']['temp'] - KELVIN, 1)
    description = data['weather'][0]['description']
    return f"À {data['name']} il fait actuellement {description} avec une température de {temp}°C et un ressentie de {feels_like}"