import asyncio
import logging
from aiogram import bot, Dispatcher, types
from aiogram.filters.command import Command

ogging.basicConfig(level=logging.INFO)
# Объект бота
bot = Bot(token="8207509603:AAEnIpcJrPvv5ahrx0Wnj5sUf0zn6acv4mY")
# Диспетчер
dp = Dispatcher()

# Хэндлер на команду /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Hello!")

# Запуск процесса поллинга новых апдейтов
async def main():
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())