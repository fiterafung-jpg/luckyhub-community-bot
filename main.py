
import os
import threading
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

SUPPORT_LINK = "https://t.me/@mirasilia"
VIP_LINK = "https://t.me/USERNAME_VIP"
GROUP_LINK = "https://https://t.me/mega888_malaysia1"

web = Flask(__name__)

@web.route("/")
def home():
    return "Telegram Bot is Running!", 200


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⭐ VIP", url=VIP_LINK)],
        [InlineKeyboardButton("🎁 BONUS", callback_data="bonus")],
        [InlineKeyboardButton("💬 SUPPORT", url=SUPPORT_LINK)],
        [InlineKeyboardButton("👥 JOIN GROUP", url=GROUP_LINK)]
    ]

    await update.message.reply_text(
        "👋 Welcome!\n\n"
        "Selamat datang ke Community Support Bot.\n\n"
        "Sila pilih menu di bawah:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⭐ VIP INFORMATION\n\n"
        "Untuk maklumat VIP, sila hubungi admin:\n"
        + SUPPORT_LINK
    )


async def bonus(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 BONUS INFORMATION\n\n"
        "Sila hubungi admin untuk maklumat dan syarat terkini."
    )


async def support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💬 CUSTOMER SUPPORT\n\n"
        "Hubungi admin di sini:\n" + SUPPORT_LINK
    )


async def join_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👥 JOIN OUR COMMUNITY\n\n"
        + GROUP_LINK
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "bonus":
        await query.message.reply_text(
            "🎁 BONUS INFORMATION\n\n"
            "Sila hubungi admin untuk maklumat terkini."
        )


def run_web():
    port = int(os.environ.get("PORT", 10000))
    web.run(host="0.0.0.0", port=port, use_reloader=False)


if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    threading.Thread(target=run_web, daemon=True).start()

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("vip", vip))
    app.add_handler(CommandHandler("bonus", bonus))
    app.add_handler(CommandHandler("support", support))
    app.add_handler(CommandHandler("join_group", join_group))

    from telegram.ext import CallbackQueryHandler
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Telegram Bot Started!")

    app.run_polling(drop_pending_updates=True)

