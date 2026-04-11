from bot import run_bot
from dotenv import load_dotenv
import os

#import API keys
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")



run_bot(TELEGRAM_TOKEN)


