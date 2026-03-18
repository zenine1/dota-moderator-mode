import asyncio
import os
import re
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import BaseFilter
from dotenv import load_dotenv

# Загружаем переменные из .env файла (для локального запуска)
load_dotenv()

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# 1. Получаем токен из переменных окружения
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    logging.error("Ошибка: Переменная BOT_TOKEN не найдена!")
    exit()

# 2. Расширенный список паттернов (корни слов)
FORBIDDEN_PATTERNS = [
    r'd[o0]t[aо]', r'д[оо]т[аа]', r'дотк[ае]', 
    r'd[o0]tk[a]', r'пудж', r'pudge', r'инвокер', 
    r'invoker', r'гуль', r'dead\s?inside'
]

class DotaFilter(BaseFilter):
    async def __call__(self, message: types.Message) -> bool:
        if not message.text:
            return False
        
        # Нормализация: убираем лишнее, оставляем только буквы и цифры
        text = message.text.lower()
        text = re.sub(r'[^а-яa-z0-9\s]', '', text) 
        
        return any(re.search(pattern, text) for pattern in FORBIDDEN_PATTERNS)

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(DotaFilter())
async def handle_dota(message: types.Message):
    try:
        # Ответ пользователю
        await message.reply("⚠️ Обнаружено упоминание запрещенной игры. Соблюдайте правила чата!")
        
        # Логика удаления (раскомментируйте, если бот — админ)
        # await message.delete()
        
    except Exception as e:
        logging.error(f"Ошибка: {e}")

async def main():
    logging.info("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
