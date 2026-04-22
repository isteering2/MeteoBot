import logging
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram import Update
from meteo import get_weather, format_weather, format_sun

logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        logger.info("User %s started the bot", update.effective_user.username)

        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            parse_mode="Markdown",
            text=(
                "👋 *Bienvenue sur MeteoBot !*\n"
                "Ton assistant météo personnel sur Telegram.\n"
                "\n"
                "📋 *Commandes disponibles :*\n"
                "🌡 `/meteo` _ville_ — Météo actuelle\n"
                "☀️ `/sun` _ville_ — Lever/coucher du soleil & indice UV\n"
                "\n"
                "💡 *Exemple :*\n"
                "`/meteo Paris`\n"
                "`/sun Lyon`\n"
            ),
        )

    except Exception:
        logger.exception("Error in start handler")


async def meteo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        openweather_token = context.bot_data["openweather_token"]

        if not context.args:
            logger.warning(
                "User %s sent /meteo without city", update.effective_user.username
            )
            await update.message.reply_text(
                "⚠️ *Veuillez entrer un nom de ville.*\nExemple : `/meteo Paris`",
                parse_mode="Markdown",
            )
            return

        city = " ".join(context.args)
        logger.info("User %s requested /meteo %s", update.effective_user.username, city)

        data = get_weather(city, openweather_token)

        if data is None:
            logger.warning("City not found: %s", city)
            await update.message.reply_text(
                "⚠️ *Ville introuvable.*\nVérifiez le nom et réessayez.",
                parse_mode="Markdown",
            )
            return

        await update.message.reply_text(format_weather(data), parse_mode="Markdown")

    except Exception:
        logger.exception("Unexpected error in meteo handler")


async def sun(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        openweather_token = context.bot_data["openweather_token"]

        if not context.args:
            logger.warning(
                "User %s sent /sun without city", update.effective_user.username
            )
            await update.message.reply_text(
                "⚠️ *Veuillez entrer un nom de ville.*\nExemple : `/sun Paris`",
                parse_mode="Markdown",
            )
            return

        city = " ".join(context.args)
        logger.info("User %s requested /sun %s", update.effective_user.username, city)

        data = get_weather(city, openweather_token)

        if data is None:
            logger.warning("City not found: %s", city)
            await update.message.reply_text(
                "⚠️ *Ville introuvable.*\nVérifiez le nom et réessayez.",
                parse_mode="Markdown",
            )
            return

        await update.message.reply_text(format_sun(data), parse_mode="Markdown")

    except Exception:
        logger.exception("Unexpected error in sun handler")


def run_bot(TELEGRAM_TOKEN, OPENWEATHER_TOKEN):
    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    application.bot_data["openweather_token"] = OPENWEATHER_TOKEN

    # creation of handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("meteo", meteo))
    application.add_handler(CommandHandler("sun", sun))

    application.run_polling()
