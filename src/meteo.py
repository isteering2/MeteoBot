import requests
from datetime import datetime, timedelta, timezone
import logging

logger = logging.getLogger(__name__)

KELVIN = 273.15


def get_weather(city, KEY):
    try:
        response = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}&lang=fr",
            timeout=5,
        )

        response.raise_for_status()
        data = response.json()

        # cod 200 = success, 404 = city not found
        if data["cod"] != 200:
            logger.warning("City not found or API error: %s", city)
            return None

        return data

    except requests.exceptions.RequestException:
        logger.exception("Network/API error in get_weather for city=%s", city)
        return None

    except Exception:
        logger.exception("Unexpected error in get_weather for city=%s", city)
        return None


def format_weather(data):
    try:
        city = data["name"]
        country = data["sys"]["country"]

        # convert Kelvin to Celsius
        temp = round(data["main"]["temp"] - KELVIN, 1)
        feels_like = round(data["main"]["feels_like"] - KELVIN, 1)
        humidity = data["main"]["humidity"]

        # convert m/s to km/h
        wind = round(data["wind"]["speed"] * 3.6, 1)
        description = data["weather"][0]["description"]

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

    except Exception:
        logger.exception("Error formatting weather data")
        return "⚠️ Erreur lors du formatage des données météo"


def format_sun(data):
    try:
        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]

        sunrise = data["sys"]["sunrise"]
        sunset = data["sys"]["sunset"]

        city = data["name"]
        country = data["sys"]["country"]

        timezone_offset = data["timezone"]
        cloud = data["clouds"]["all"]

        # convert Unix timestamp to local time using timezone offset
        tz = timezone(timedelta(seconds=timezone_offset))

        sunrise_dt = datetime.fromtimestamp(sunrise, tz)
        sunset_dt = datetime.fromtimestamp(sunset, tz)

        uv = get_uv_index(lat, lon)

        return (
            f"📍 *{city}* — {country}\n"
            f"\n"
            f"🌅 Lever du soleil : *{sunrise_dt.strftime('%H:%M')}*\n"
            f"🌇 Coucher du soleil : *{sunset_dt.strftime('%H:%M')}*\n"
            f"\n"
            f"☁️ Nuage: *{cloud}%*\n"
            f"\n"
            f"L'indice UV max est de {uv}"
        )

    except Exception:
        logger.exception("Error formatting sun data")
        return "⚠️ Erreur lors du formatage des données soleil"


def get_uv_index(lat, lon):
    try:
        response = requests.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=uv_index_max&forecast_days=1",
            timeout=5,
        )

        response.raise_for_status()
        data = response.json()

        return data["daily"]["uv_index_max"][0]

    except Exception:
        logger.exception("Error getting UV index lat=%s lon=%s", lat, lon)
        return "N/A"
