import requests

KELVIN = 273.15

def get_weather(city, KEY):
    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}&lang=fr")
    return response.json()

def format_weather(data):
    city = data['name']
    country = data['sys']['country']
    temp = round(data['main']['temp'] - KELVIN, 1)
    feels_like = round(data['main']['feels_like'] - KELVIN, 1)
    humidity = data['main']['humidity']
    wind = round(data['wind']['speed'] * 3.6, 1)
    description = data['weather'][0]['description']

    return (
        f"📍 *{city}* — {country}\n"
        f"_{description}_\n"
        f"\n"
        f"🌡 *{temp}°C*\n"
        f"\n"
        f"Ressenti *{feels_like}°C*\n"
        f"💧 Humidité *{humidity}%*\n"
        f"💨 Vent *{wind} km/h*"
    )
