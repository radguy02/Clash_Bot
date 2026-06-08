from telegram import Update
from telegram.ext import ContextTypes
from keyboards.start_menu import start_menu

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Clash Bot ⚔️",
        reply_markup=start_menu()
    )


async def start_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "add_player":
        context.user_data["awaiting_tag"] = True
        await query.message.reply_text("Send your player tag (#XXXX)")

    elif query.data == "help":
        await query.message.reply_text(
            "This bot lets you track Clash of Clans stats.\n\n"
            "Use /myinfo after setting player."
        )