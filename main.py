import asyncio
from aiogram import Bot, Dispatcher
# from data import config
from data.config import BOT_TOKEN
from handlers.users.start import router
from handlers.users.car import router2


TOKEN = BOT_TOKEN
dp = Dispatcher()


async def main() -> None:
    bot = Bot(token=TOKEN)
    dp.include_router(router)
    dp.include_router(router2)

    await dp.start_polling(bot)


if __name__ == "__main__":
    print("Bot ishlamoqda!")
    asyncio.run(main())