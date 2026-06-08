from telegram import Update
from telegram.ext import ContextTypes
from services.database import get_player
from services.clash_api import get_player_data
from keyboards.myinfo_menu import myinfo_menu

def get_short_text(tag, data):
    return (
        f"💳 Player ID: {tag}\n"
        f"👤 Name: {data.get('name', 'N/A')}\n"
        f"🏛️ Town Hall: {data.get('townHallLevel', 0)}"
    )

def get_full_text(data):
    return (
        f"👤 Name: {data.get('name', 'N/A')}\n"
        f"🏛️ Town Hall: {data.get('townHallLevel', 0)}\n"
        f"🛡️ League: {data.get('leagueTier', {}).get('name', 'Unranked')}\n"
        f"⭐ Exp Level: {data.get('expLevel', 0)}\n"
        f"⚔️ War Stars: {data.get('warStars', 0)}\n\n"
        f"🛠️ Builder Hall: {data.get('builderHallLevel', 0)}\n"
        f"🏆 Builder Trophies: {data.get('builderBaseTrophies', 0)}"
    )

async def myinfo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    tag = get_player(user_id)

    if not tag:
        await update.message.reply_text("No player set. Use /start")
        return

    data = get_player_data(tag)
    await update.message.reply_text(get_short_text(tag, data), reply_markup=myinfo_menu())

async def myinfo_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = update.effective_user.id
    tag = get_player(user_id)
    if not tag:
        await query.message.edit_text("No player set. Use /start")
        return

    data = get_player_data(tag)

    if query.data == "info":
        from keyboards.common import back_menu
        await query.message.edit_text(get_full_text(data), reply_markup=back_menu())

    elif query.data == "go_back":
        await query.message.edit_text(get_short_text(tag, data), reply_markup=myinfo_menu())

    elif query.data == "heroes":
        from keyboards.common import back_menu
        from utils.formatters import get_heroes_text
        await query.message.edit_text(get_heroes_text(data), reply_markup=back_menu())

    elif query.data == "troops":
        from keyboards.common import back_menu
        from utils.formatters import get_troops_text
        await query.message.edit_text(get_troops_text(data), reply_markup=back_menu())

    elif query.data == "spells":
        from keyboards.common import back_menu
        from utils.formatters import get_spells_text
        await query.message.edit_text(get_spells_text(data), reply_markup=back_menu())

    elif query.data == "builder_army":
        from keyboards.common import back_menu
        from utils.formatters import get_builder_base_army_text
        await query.message.edit_text(get_builder_base_army_text(data), reply_markup=back_menu())

    elif query.data == "equipments":
        from keyboards.common import back_menu
        from utils.formatters import get_equipments_text
        await query.message.edit_text(get_equipments_text(data), reply_markup=back_menu())

    elif query.data == "pets":
        from keyboards.common import back_menu
        from utils.formatters import get_pets_text
        await query.message.edit_text(get_pets_text(data), reply_markup=back_menu())