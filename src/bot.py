from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram import Update
from meteo import get_weather, format_weather, format_sun


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        parse_mode='Markdown',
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
        )
    )


async def meteo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    openweather_token = context.bot_data['openweather_token']

    if not context.args:
        await update.message.reply_text("⚠️ *Veuillez entrer un nom de ville.*\nExemple : `/meteo Paris`", parse_mode='Markdown')
        return
    city = " ".join(context.args)
    data = get_weather(city, openweather_token)
    if data is None:
        await update.message.reply_text("⚠️ *Ville introuvable.*\n Vérifiez le nom et réessayez.", parse_mode="Markdown")
        return
    await update.message.reply_text(format_weather(data), parse_mode='Markdown')


async def sun(update: Update, context: ContextTypes.DEFAULT_TYPE):
    openweather_token = context.bot_data['openweather_token']

    if not context.args:
        await update.message.reply_text("⚠️ *Veuillez entrer un nom de ville.*\nExemple : `/sun Paris`", parse_mode='Markdown')
        return

    city = " ".join(context.args)
    data = get_weather(city, openweather_token)
    if data is None:
        await update.message.reply_text("⚠️ *Ville introuvable.*\n Vérifiez le nom et réessayez.", parse_mode="Markdown")
        return
    await update.message.reply_text(format_sun(data), parse_mode='Markdown')


def run_bot(TELEGRAM_TOKEN, OPENWEATHER_TOKEN):
    # init application
    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    application.bot_data['openweather_token'] = OPENWEATHER_TOKEN
    # creation of handlers
    start_handler = CommandHandler('start', start)
    meteo_handler = CommandHandler('meteo', meteo)
    sun_handler = CommandHandler('sun', sun)
    application.add_handler(start_handler)
    application.add_handler(meteo_handler)
    application.add_handler(sun_handler)

    application.run_polling()
