from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters
)

from config import BOT_TOKEN
from handlers.start import start, start_buttons
from handlers.myinfo import myinfo, myinfo_buttons
from handlers.player_setup import handle_text, change_player, delete_player

app = ApplicationBuilder().token(BOT_TOKEN).build()

#commands
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("myinfo", myinfo))
app.add_handler(CommandHandler("changeplayer", change_player))
app.add_handler(CommandHandler("removeplayer", delete_player))

#buttons
app.add_handler(CallbackQueryHandler(start_buttons, pattern="^(add_player|help)$"))
app.add_handler(CallbackQueryHandler(myinfo_buttons, pattern="^(info|heroes|troops|spells|builder_army|pets|equipments|go_back)$"))

#text input
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

app.run_polling()