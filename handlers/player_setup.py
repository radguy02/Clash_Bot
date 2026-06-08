from telegram import Update
from telegram.ext import ContextTypes
from services.database import set_player, remove_player


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("awaiting_tag"):
        tag = update.message.text.strip()
        set_player(update.effective_user.id, tag)

        context.user_data["awaiting_tag"] = False

        await update.message.reply_text("✅ Player saved! Use /myinfo")


async def change_player(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["awaiting_tag"] = True
    await update.message.reply_text("Send new player tag")


async def delete_player(update: Update, context: ContextTypes.DEFAULT_TYPE):
    remove_player(update.effective_user.id)
    await update.message.reply_text("❌ Player removed")