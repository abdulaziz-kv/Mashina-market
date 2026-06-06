import asyncio
from aiogram import Bot, Dispatcher
from data.config import Token

from handlers.users.start import router,create_table
from handlers.users.car import router2

dp = Dispatcher()


async def main() -> None:
    bot = Bot(token=Token)
    dp.include_router(router)
    dp.include_router(router2)

    await create_table()
    await dp.start_polling(bot)


if __name__ == "__main__":
    print("Bot ishlamoqda!")
    asyncio.run(main())