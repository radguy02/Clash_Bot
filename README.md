# Clash of Clans Bot

A lightweight, asynchronous Telegram bot that integrates with the official Clash of Clans API. It allows users to link their in-game player tags to their Telegram accounts and view their Clash of Clans statistics directly within Telegram.

## Features

- **Account Linking:** Users can save their Clash of Clans player tag to the bot so they don't have to enter it every time.
- **Player Stats:** Fetch and view real-time player data, including Town Hall level, League, War Stars, and Builder Base stats.
- **Interactive Menus:** Uses Telegram's inline keyboards to navigate through different categories of player data (Heroes, Troops, Spells, Builder Army, Pets, and Equipment).
- **Local Database:** Uses a lightweight SQLite database to persistently store user-to-player-tag mappings.

## Prerequisites

- Python 3.10+
- A Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- A Clash of Clans API Key (from the [official developer portal](https://developer.clashofclans.com/))

## Installation and Setup

1. **Clone the repository** (or download the source code).
2. **Create a Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure Environment Variables:**
   Create a `.env` file in the root directory and add your secret tokens:
   ```env
   BOT_TOKEN="your_telegram_bot_token_here"
   CLASH_API_KEY="your_clash_of_clans_api_key_here"
   ```

## Usage

1. **Start the bot:**
   Ensure your virtual environment is active, then run:
   ```bash
   python3 main.py
   ```
2. **Interact with the bot:**
   - Send `/start` to begin and link your player tag.
   - Send `/myinfo` to view your stats.
   - Send `/changeplayer` to update your linked tag.
   - Send `/removeplayer` to delete your tag from the database.

## Project Structure

- `main.py`: The entry point that sets up the bot application and registers command handlers.
- `config.py`: Loads environment variables safely using `python-dotenv`.
- `handlers/`: Contains the logic for processing user commands (`start.py`, `myinfo.py`, `player_setup.py`).
- `services/`: Contains the database connection logic (`database.py`) and external API integration (`clash_api.py`).
- `keyboards/`: Contains the inline keyboard layouts for interactive menus.
- `utils/`: Contains helpers for formatting data and validating player tags.
- `data/`: The directory where the local SQLite database (`bot.db`) is stored.
