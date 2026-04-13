from bot import run_bot
from meteo import get_weather, format_weather, format_sun
from dotenv import load_dotenv
import os

# import API keys
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENWEATHERMAP_TOKEN = os.getenv("OPENWEATHERMAP_TOKEN")


run_bot(TELEGRAM_TOKEN, OPENWEATHERMAP_TOKEN)

data = get_weather("bonjour", OPENWEATHERMAP_TOKEN)
print(data)
