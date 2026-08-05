from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8237380199:AAH1724-EDo2b-aT5BToajJdENknZm8Qg68"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎉 My Micro Jobs Bot এ স্বাগতম!\n\n"
        "এখনও কাজ শুরু হয়নি।"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
