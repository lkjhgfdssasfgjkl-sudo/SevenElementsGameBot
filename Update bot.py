
import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 به بازی Seven Elements  خوش آمدی!\n\n"
        "قدرت عناصر در دستان توست!\n"
        "برای شروع بازی از /game استفاده کن."
    )

async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚔️ بازی Seven Elements\n"
        "عناصر هشت‌گانه به‌زودی وارد میدان می‌شوند!"
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("game", game))
    app.run_polling()

if __name__ == "__main__":
    main()

