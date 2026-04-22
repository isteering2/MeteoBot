import logging
import os

from dotenv import load_dotenv
from bot import run_bot

# import API keys
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENWEATHERMAP_TOKEN = os.getenv("OPENWEATHERMAP_TOKEN")

# logger configuration
logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO
)

logger = logging.getLogger(__name__)
logger.info("Bot starting...")
try:
    run_bot(TELEGRAM_TOKEN, OPENWEATHERMAP_TOKEN)

except Exception:
    logger.exception("Fatal error while running bot")
    exit(1)
