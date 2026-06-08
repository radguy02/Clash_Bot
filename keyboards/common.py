from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def back_menu():
    keyboard = [
        [InlineKeyboardButton("Go Back", callback_data="go_back")]
    ]
    return InlineKeyboardMarkup(keyboard)
