from aiofiles.os import remove
from aiogram import types, filters, Router, F
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove
from asyncpg import connect
from data.config import DATABASE_URL

router = Router()


async def connect_database():
    return await connect(DATABASE_URL)


async def create_table():
    connected = await connect_database()

    await connected.execute("""
        CREATE TABLE IF NOT EXISTS telebot_users(
            id BIGSERIAL PRIMARY KEY,
            user_id BIGINT UNIQUE,
            username TEXT,
            phone_number TEXT
        )
    """)

    await connected.close()


async def user_exists(user_id):
    connected = await connect_database()
    result = await connected.fetchval("SELECT user_id FROM telebot_users WHERE user_id = $1", user_id)
    await connected.close()
    return bool(result)


contact_button = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="Raqam yuborish",
                request_contact=True
            )
        ]
    ],
    resize_keyboard=True,
)


@router.message(filters.Command("start"))
async def start_handler(msg: types.Message):
    if await user_exists(msg.from_user.id):
        await msg.answer(f"Hurmatli {msg.from_user.username},\n"
                         f"Siz allaqachon ro'yxatdan o'tgansiz!\n"
                         f"Mashina sotib olishni xohlasangiz: /car")
    else:
        await msg.answer(
            "Telefon raqamingizni yuboring",
            reply_markup=contact_button,
        )


@router.message(F.contact)
async def contact_handler(msg: types.Message):
    if await user_exists(msg.from_user.id):
        await msg.answer("Siz allaqachon ro'yxatdan o'tgansiz!")
        return

    connected = await connect_database()
    await connected.execute("""
        INSERT INTO telebot_users(user_id, username, phone_number)
        VALUES($1, $2, $3)
        ON CONFLICT(user_id) DO NOTHING
    """,
                            msg.from_user.id,
                            msg.from_user.username,
                            msg.contact.phone_number
                            )
    await connected.close()

    await msg.answer(
        f"Hurmatli {msg.from_user.username},\n"
        f"Siz bizning omadli foydalanuvchilarimiz safidasiz!\n"
        f"Mashina sotib olishni xohlasangiz: /car",
        reply_markup=ReplyKeyboardRemove()
    )