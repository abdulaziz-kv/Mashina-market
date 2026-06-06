from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

cars = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Classic", callback_data="classic"),
            InlineKeyboardButton(text="Valuable", callback_data="valuable")
        ],
    ]
)

Valuable = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="BMW", callback_data="bmw"),
            InlineKeyboardButton(text="Lamborghini", callback_data="lamborghini"),
            InlineKeyboardButton(text="Mercedes-Benz", callback_data="mercedes"),
            InlineKeyboardButton(text="Bugatti", callback_data="bugatti"),
        ],
        [
            InlineKeyboardButton(text="Audi", callback_data="audi"),
            InlineKeyboardButton(text="Cadillac", callback_data="cadillac"),
            InlineKeyboardButton(text="Corvette", callback_data="corvette"),
            InlineKeyboardButton(text="BYD", callback_data="byd"),
        ],
        [
            InlineKeyboardButton(text="KIA", callback_data="kia"),
            InlineKeyboardButton(text="Porsche", callback_data="porsche"),
            InlineKeyboardButton(text="Aston Martin", callback_data="aston"),
            InlineKeyboardButton(text="Rolls Royce", callback_data="rolls"),
        ],
        [
            InlineKeyboardButton(text="Ferrari", callback_data="ferrari"),
            InlineKeyboardButton(text="Bentley", callback_data="bentley"),
            InlineKeyboardButton(text="Maserati", callback_data="maserati"),
            InlineKeyboardButton(text="McLaren", callback_data="mclaren"),
        ]
    ]
)

Classic = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Nexia", callback_data="nexia"),
            InlineKeyboardButton(text="Damas", callback_data="damas"),
            InlineKeyboardButton(text="Malibu", callback_data="malibu"),
            InlineKeyboardButton(text="Tracker", callback_data="tracker"),
        ],
        [
            InlineKeyboardButton(text="Cobalt", callback_data="cobalt"),
            InlineKeyboardButton(text="Monza", callback_data="monza"),
            InlineKeyboardButton(text="Spark", callback_data="spark"),
            InlineKeyboardButton(text="Labo", callback_data="labo"),
        ],
        [
            InlineKeyboardButton(text="Epica", callback_data="epica"),
            InlineKeyboardButton(text="Lacetti", callback_data="lacetti"),
            InlineKeyboardButton(text="Matiz", callback_data="matiz"),
            InlineKeyboardButton(text="Onix", callback_data="onix"),
        ],
        [
            InlineKeyboardButton(text="Gentra", callback_data="gentra"),
            InlineKeyboardButton(text="Captiva", callback_data="captiva"),
            InlineKeyboardButton(text="Orlando", callback_data="orlando"),
            InlineKeyboardButton(text="Jiguli 2107", callback_data="jiguli"),
        ]
    ]
)

Xususiyat = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Yili", callback_data="yil"),
            InlineKeyboardButton(text="Rangi", callback_data="rang"),
            InlineKeyboardButton(text="Narxi", callback_data="narx"),
        ],
    ]
)

Rangi = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Oq", callback_data="oq"),
            InlineKeyboardButton(text="Qora", callback_data="qora"),
            InlineKeyboardButton(text="Ko'k", callback_data="kok"),
            InlineKeyboardButton(text="Delfin", callback_data="delfin"),
        ],
        [
            InlineKeyboardButton(text="Jigarrang", callback_data="jigarrang"),
            InlineKeyboardButton(text="Baqlajon", callback_data="baqlajon"),
            InlineKeyboardButton(text="Qizil", callback_data="qizil"),
            InlineKeyboardButton(text="Sariq", callback_data="sariq"),
        ],
        [
            InlineKeyboardButton(text="Yashil", callback_data="yashil"),
            InlineKeyboardButton(text="Kulrang", callback_data="kulrang"),
            InlineKeyboardButton(text="Oltinrang", callback_data="oltin"),
            InlineKeyboardButton(text="Kumushrang", callback_data="kumush"),
        ]
    ]
)

Yili = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="1990 - 2000", callback_data="1990_2000"),
            InlineKeyboardButton(text="2001 - 2005", callback_data="2001_2005"),
            InlineKeyboardButton(text="2006 - 2010", callback_data="2006_2010"),
            InlineKeyboardButton(text="2011 - 2015", callback_data="2011_2015"),
        ],
        [
            InlineKeyboardButton(text="2016 - 2018", callback_data="2016_2018"),
            InlineKeyboardButton(text="2019 - 2021", callback_data="2019_2021"),
            InlineKeyboardButton(text="2022 - 2024", callback_data="2022_2024"),
            InlineKeyboardButton(text="2025 - hozirgacha", callback_data="2025_now"),
        ]
    ]
)

Narxi = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="3000$ - 5000$", callback_data="3000_5000"),
            InlineKeyboardButton(text="5000$ - 7000$", callback_data="5000_7000"),
            InlineKeyboardButton(text="7000$ - 9000$", callback_data="7000_9000"),
            InlineKeyboardButton(text="9000$ - 11000$", callback_data="9000_11000"),
        ],
        [
            InlineKeyboardButton(text="11000$ - 13000$", callback_data="11000_13000"),
            InlineKeyboardButton(text="13000$ - 15000$", callback_data="13000_15000"),
            InlineKeyboardButton(text="15000$ - 20000$", callback_data="15000_20000"),
            InlineKeyboardButton(text="20000$+", callback_data="20000_plus"),
        ],
        [
            InlineKeyboardButton(text="50000$+ 🔥", callback_data="50000_plus"),
            InlineKeyboardButton(text="100000$+ 💎", callback_data="100000_plus"),
        ]
    ]
)

market = InlineKeyboardMarkup(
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