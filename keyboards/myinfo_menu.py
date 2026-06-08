from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def myinfo_menu():
    keyboard = [
        [InlineKeyboardButton("Player Info", callback_data="info")],
        [InlineKeyboardButton("Heroes", callback_data="heroes"),
         InlineKeyboardButton("Troops", callback_data="troops")],
        [InlineKeyboardButton("Spells", callback_data="spells"),
         InlineKeyboardButton("Pets", callback_data="pets")],
        [InlineKeyboardButton("Equipments", callback_data="equipments")],
        [InlineKeyboardButton("Builder Base Army", callback_data="builder_army")]
    ]
    return InlineKeyboardMarkup(keyboard)