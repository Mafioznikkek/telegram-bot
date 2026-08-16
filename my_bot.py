import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Загружаем переменные из .env файла
load_dotenv()

# Получаем токен из переменной окружения (ПРАВИЛЬНО!)
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Проверка: если токен не найден
if not BOT_TOKEN:
    raise ValueError("Токен не найден! Создайте файл .env с BOT_TOKEN=ваш_токен")

# Настройка логирования
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- Обработчики команд ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привет! Я простой бот. Напиши мне что-нибудь, и я повторю."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Доступные команды:\n"
        "/start - приветствие\n"
        "/help - эта справка\n\n"
        "Просто отправь любое текстовое сообщение, и я его повторю."
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text
    await update.message.reply_text(f"Вы сказали: {text}")

# --- Главная функция ---
def main() -> None:
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    logger.info("Бот запущен...")
    application.run_polling()

if __name__ == "__main__":
    main()