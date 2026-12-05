import os
import logging
import asyncio
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Load environment variables
load_dotenv()

def load_secrets():
    secrets = {}
    if os.path.exists("config.txt"):
        with open("config.txt", "r") as f:
            for line in f:
                if "=" in line:
                    key, value = line.split("=", 1)
                    secrets[key.strip()] = value.strip()
    return secrets

secrets = load_secrets()
TOKEN = secrets.get("TELEGRAM_TOKEN")

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    This function handles the /start command.
    """
    await update.message.reply_text("Hello! I am your Visa Slot Bot. I'm currently in 'Test Mode'.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    This function echoes the user's message.
    """
    received_text = update.message.text
    await update.message.reply_text(f"You said: {received_text}")

def main():
    """
    Entry point for the bot.
    """
    if not TOKEN:
        logger.error("TELEGRAM_TOKEN not found in secrets.txt")
        return

    logger.info("Starting bot with token: %s...", TOKEN[:5])

    # Create the application
    application = Application.builder().token(TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), echo))

    # Run the bot
    application.run_polling()

if __name__ == "__main__":
    main()
