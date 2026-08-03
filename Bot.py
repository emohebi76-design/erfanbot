import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getevn("8811445668:AAHeBymK-UyLF_0Ods_8ybey-RV_aeQ2CHE")

bot = Bot(token=TOKEN)

dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("سلام 👋\nربات عرفان فیلتر فعال شد ✅")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())