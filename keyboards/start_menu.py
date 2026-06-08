from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def start_menu():
    keyboard = [
        [InlineKeyboardButton("Add Player", callback_data="add_player")],
        [InlineKeyboardButton("Help", callback_data="help")]
    ]
    return InlineKeyboardMarkup(keyboard)