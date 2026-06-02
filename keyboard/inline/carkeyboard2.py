
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

bozor = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Mashinani ko'rish",
                url="https://www.olx.uz/transport/legkovye-avtomobili/chevrolet/?currency=UZS"
            )
        ],
        [
            InlineKeyboardButton(
                text="Boshqa mashina tanlash",
                callback_data="other_car"
            )
        ],
        [
            InlineKeyboardButton(
                text="Ulashish",
                switch_inline_query="Chevrolet mashinalarini ko'ring!"
            )
        ],
        [
            InlineKeyboardButton(
                text="Saytga o'tish",
                url="https://www.olx.uz"
            )
        ]
    ]
)