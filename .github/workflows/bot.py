import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests


logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)


TELEGRAM_TOKEN = '*****************'
OPENWEATHER_API_KEY = '338851f1a5869a65001f2a6726d35abc'
CITY = 'Stavropol,RU'  # Можно заменить на другой город Ставропольского края, например: 'Pyatigorsk,RU'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот погоды для Ставропольского края 🌞\n"
        "Напиши /weather, чтобы узнать текущую погоду в Ставрополе."
    )

async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={OPENWEATHER_API_KEY}&units=metric&lang=ru"
    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            await update.message.reply_text("❌ Город не найден или ошибка API.")
            return

        
        city_name = data["name"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"].capitalize()
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        
        message = (
            f"🌤 Погода в {city_name}:\n"
            f"Температура: {temp}°C (ощущается как {feels_like}°C)\n"
            f"Описание: {description}\n"
            f"Влажность: {humidity}%\n"
            f"Ветер: {wind_speed} м/с"
        )

        await update.message.reply_text(message)

    except Exception as e:
        logger.error(f"Ошибка при получении погоды: {e}")
        await update.message.reply_text("⚠️ Произошла ошибка при получении погоды. Попробуйте позже.")

def main():
    
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("weather", weather))

    
    logger.info("Бот запущен...")
    application.run_polling()

if __name__ == '__main__':
    main()