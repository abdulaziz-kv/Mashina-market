from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.types import message, CallbackQuery
from keyboard.default.carkeyboard import cars, Valuable, Classic, Xususiyat, Rangi, Yili, Narxi
from state.carState import CarState, FeatureState
from aiogram.fsm.context import FSMContext
from keyboard.inline.carkeyboard2 import bozor



router2 = Router()

car_name = ""

@router2.message(Command("car"))
async def car_handler(msg: types.Message):
    await msg.answer("Choose a car type:", reply_markup=cars)

@router2.message(F.text == "Classic")
async def classic_handler(msg: types.Message, state: FSMContext):
    await msg.answer("Choose one of the classic cars:", reply_markup=Classic)
    await state.set_state(CarState.car_name)

@router2.message(F.text == "Valuable")
async def valuable_handler(msg: types.Message, state: FSMContext):
    await msg.answer("Choose one of the valuable cars:", reply_markup=Valuable)
    await state.set_state(CarState.car_name)

@router2.message(CarState.car_name)
async def feature_handler(msg: types.Message, state: FSMContext):
    mashinalar = []
    r = len(Classic.keyboard)
    for i in range(r):
        r2 = len(Classic.keyboard[i])
        for j in range(r2):
            mashinalar.append(Classic.keyboard[i][j].text)
    if msg.text not in mashinalar:
        await msg.answer("Bunaqa mashina yo'q")
        return
    global car_name
    car_name = msg.text
    await msg.answer("Choose one of the features:", reply_markup=Xususiyat)
    await state.set_state(FeatureState.car_feature)

@router2.message(F.text == "Yili")
async def year_handler(msg: types.Message, state: FSMContext):
    await msg.answer("Choose the release year:", reply_markup=Yili)

@router2.message(F.text == "Narxi")
async def price_handler(msg: types.Message, state: FSMContext):
    await msg.answer("Choose the price of the car:", reply_markup=Narxi)

@router2.message(F.text == "Rangi")
async def color_handler(msg: types.Message, state: FSMContext):
    await msg.answer("Choose a color:", reply_markup=Rangi)

router2.callback_query(F.data == "view_car")
async def view_car_handler(call: CallbackQuery):
    await call.message.answer(
        "https://www.olx.uz/transport/legkovye-avtomobili/chevrolet/?currency=UZS"
    )
    await call.answer()


@router2.callback_query(F.data == "share_car")
async def share_car_handler(call: CallbackQuery):
    await call.message.answer(
        "Bu havolani do'stlaringizga yuboring:\n"
        "https://www.olx.uz/transport/legkovye-avtomobili/chevrolet/?currency=UZS"
    )
    await call.answer()


@router2.callback_query(F.data == "other_car")
async def other_car_handler(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.answer(
        "Choose a car type:",
        reply_markup=cars
    )
    await call.answer()

@router2.message(FeatureState.car_feature)
async def feature_handler(msg: types.Message, state: FSMContext):
    global car_name
    await msg.answer(
        f"Your car is ready to purchase!\n"
        f"Model: {car_name}\n"
        f"Feature: {msg.text}",
        reply_markup=bozor
    )
