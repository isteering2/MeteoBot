# MeteoBot

Bot Telegram météo en Python. Obtenez la météo en temps réel pour n'importe quelle ville directement depuis Telegram.
[@meteoboot_bot](https://t.me/meteoboot_bot)

## Fonctionnalités

- `/meteo <ville>` — Température, ressenti, humidité et vent
- `/sun <ville>` — Lever/coucher du soleil et indice UV

## Installation

1. Cloner le repo
git clone https://github.com/TON_USERNAME/meteoboot.git
cd meteoboot

2. Créer et activer l'environnement virtuel
python -m venv .venv
source .venv/bin/activate

3. Installer les dépendances
pip install -r requirements.txt

4. Configurer les variables d'environnement
Créer un fichier `.env` à la racine :
TELEGRAM_BOT_TOKEN=ton_token_ici
OPENWEATHERMAP_TOKEN=ta_clé_ici

5. Lancer le bot
python src/main.py

## Technologies

- [python-telegram-bot](https://python-telegram-bot.org/)
- [OpenWeatherMap API](https://openweathermap.org/api)
- [Open-Meteo API](https://open-meteo.com/)