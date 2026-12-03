
import os
import random
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

ELEMENTS = [
    ("🔥", "آتش"),
    ("💧", "آب"),
    ("🌍", "زمین"),
    ("🌪️", "باد"),
    ("❄️", "یخ"),
    ("⚡", "صاعقه"),
    ("🌑", "تاریکی"),
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎮 شروع بازی", callback_data="play")]
    ]

    await update.message.reply_text(
        "⚔️ به دنیای هفت عنصر خوش آمدی!\n\n"
        "در این جهان هفت نیروی افسانه‌ای وجود دارد.\n"
        "آماده‌ای عنصر خودت را کشف کنی؟",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    element = random.choice(ELEMENTS)

    keyboard = [
        [InlineKeyboardButton("🔄 انتخاب دوباره", callback_data="play")]
    ]

    text = (
        "✨ عنصر تو انتخاب شد!\n\n"
        f"{element[0]} عنصر تو: {element[1]}\n\n"
        "قدرت خودت را کشف کن!"
    )

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await update.message.reply_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

async def main():
    token = os.environ.get("BOT_TOKEN")

    if not token:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است.")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("game", play))
    app.add_handler(CommandHandler("play", play))
    app.add_handler(CallbackQueryHandler(play, pattern="^play$"))

    print("Seven Elements Bot is running!")

    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.idle()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
