from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

cars = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="Classic"),
            KeyboardButton(text="Valuable")
        ],
    ]
)

Valuable = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="BMW"),
            KeyboardButton(text="Lamborghini"),
            KeyboardButton(text="Mercedes-Benz"),
            KeyboardButton(text="Bugatti"),
        ],
        [
            KeyboardButton(text="Audi"),
            KeyboardButton(text="Cadillac"),
            KeyboardButton(text="Corvette"),
            KeyboardButton(text="BYD"),
        ],
        [
            KeyboardButton(text="KIA"),
            KeyboardButton(text="Porsche"),
            KeyboardButton(text="Aston Martin"),
            KeyboardButton(text="Rolls Royce"),
        ],
        [
            KeyboardButton(text="Ferrari"),
            KeyboardButton(text="Bentley"),
            KeyboardButton(text="Maserati"),
            KeyboardButton(text="McLaren"),
        ]
    ]
)

Classic = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="Nexia"),
            KeyboardButton(text="Damas"),
            KeyboardButton(text="Malibu"),
            KeyboardButton(text="Tracker"),
        ],
        [
            KeyboardButton(text="Cobalt"),
            KeyboardButton(text="Monza"),
            KeyboardButton(text="Spark"),
            KeyboardButton(text="Labo"),
        ],
        [
            KeyboardButton(text="Epica"),
            KeyboardButton(text="Lacetti"),
            KeyboardButton(text="Matiz"),
            KeyboardButton(text="Onix"),
        ],
        [
            KeyboardButton(text="Gentra"),
            KeyboardButton(text="Captiva"),
            KeyboardButton(text="Orlando"),
            KeyboardButton(text="Jiguli 2107"),
        ]
    ]
)

Xususiyat = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="Yili"),
            KeyboardButton(text="Rangi"),
            KeyboardButton(text="Narxi"),
        ],
    ]
)

Rangi = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="Oq"),
            KeyboardButton(text="Qora"),
            KeyboardButton(text="Ko'k"),
            KeyboardButton(text="Delfin"),
        ],
        [
            KeyboardButton(text="Jigarrang"),
            KeyboardButton(text="Baqlajon"),
            KeyboardButton(text="Qizil"),
            KeyboardButton(text="Sariq"),
        ],
        [
            KeyboardButton(text="Yashil"),
            KeyboardButton(text="Kulrang"),
            KeyboardButton(text="Oltinrang"),
            KeyboardButton(text="Kumushrang"),
        ]
    ]
)

Yili = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="1990 - 2000"),
            KeyboardButton(text="2001 - 2005"),
            KeyboardButton(text="2006 - 2010"),
            KeyboardButton(text="2011 - 2015"),
        ],
        [
            KeyboardButton(text="2016 - 2018"),
            KeyboardButton(text="2019 - 2021"),
            KeyboardButton(text="2022 - 2024"),
            KeyboardButton(text="2025 - hozirgacha"),
        ]
    ]
)

Narxi = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [
            KeyboardButton(text="3000$ - 5000$"),
            KeyboardButton(text="5000$ - 7000$"),
            KeyboardButton(text="7000$ - 9000$"),
            KeyboardButton(text="9000$ - 11000$"),
        ],
        [
            KeyboardButton(text="11000$ - 13000$"),
            KeyboardButton(text="13000$ - 15000$"),
            KeyboardButton(text="15000$ - 20000$"),
            KeyboardButton(text="20000$+"),
        ],
        [
            KeyboardButton(text="50000$+ 🔥"),
            KeyboardButton(text="100000$+ 💎"),
        ]
    ]
)