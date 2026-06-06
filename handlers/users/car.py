from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from keyboard.inline.carkeyboard2 import market, cars, Valuable, Classic, Xususiyat, Rangi, Yili, Narxi

router2 = Router()
car_name = ""


@router2.message(Command("car"))
async def car_handler(msg: types.Message):
    await msg.answer("Mashina turini tanlang:", reply_markup=cars)


@router2.callback_query(F.data == "classic")
async def classic_handler(call: CallbackQuery, state: FSMContext):
    await call.message.edit_text("Classic mashinalardan birini tanlang:", reply_markup=Classic)
    await state.set_state("car")
    await call.answer()


@router2.callback_query(F.data == "valuable")
async def valuable_handler(call: CallbackQuery, state: FSMContext):
    await call.message.edit_text("Valuable mashinalardan birini tanlang:", reply_markup=Valuable)
    await state.set_state("car")
    await call.answer()


@router2.callback_query(F.data == "yil")
async def year_handler(call: CallbackQuery):
    await call.message.edit_text("Yilni tanlang:", reply_markup=Yili)
    await call.answer()


@router2.callback_query(F.data == "rang")
async def color_handler(call: CallbackQuery):
    await call.message.edit_text("Rangni tanlang:", reply_markup=Rangi)
    await call.answer()


@router2.callback_query(F.data == "narx")
async def price_handler(call: CallbackQuery):
    await call.message.edit_text("Narxni tanlang:", reply_markup=Narxi)
    await call.answer()


@router2.callback_query()
async def check_car(call: CallbackQuery, state: FSMContext):
    global car_name

    if await state.get_state() == "car":
        classic_cars = []
        for row in Classic.inline_keyboard:
            for btn in row:
                classic_cars.append(btn.callback_data)

        valuable_cars = []
        for row in Valuable.inline_keyboard:
            for btn in row:
                valuable_cars.append(btn.callback_data)

        if call.data not in classic_cars + valuable_cars:
            await call.answer("Bunday mashina yo'q!", show_alert=True)
            return

        for row in Classic.inline_keyboard:
            for btn in row:
                if btn.callback_data == call.data:
                    car_name = btn.text
        for row in Valuable.inline_keyboard:
            for btn in row:
                if btn.callback_data == call.data:
                    car_name = btn.text

        await call.message.edit_text(f"Siz {car_name} ni tanladingiz. Endi xususiyatni tanlang:",
                                     reply_markup=Xususiyat)
        await state.set_state("feature")
        await call.answer()

    elif await state.get_state() == "feature":
        if call.data in ["yil", "rang", "narx"]:
            return
        else:
            for row in Rangi.inline_keyboard:
                for btn in row:
                    if btn.callback_data == call.data:
                        await call.message.edit_text(f"Sizning mashinangiz:\nModel: {car_name}\nRangi: {btn.text}",
                                                     reply_markup=market)
                        await state.clear()
                        await call.answer()
                        return

            for row in Yili.inline_keyboard:
                for btn in row:
                    if btn.callback_data == call.data:
                        await call.message.edit_text(f"Sizning mashinangiz:\nModel: {car_name}\nYili: {btn.text}",
                                                     reply_markup=market)
                        await state.clear()
                        await call.answer()
                        return

            for row in Narxi.inline_keyboard:
                for btn in row:
                    if btn.callback_data == call.data:
                        await call.message.edit_text(f"Sizning mashinangiz:\nModel: {car_name}\nNarxi: {btn.text}",
                                                     reply_markup=market)
                        await state.clear()
                        await call.answer()
                        return


@router2.callback_query(F.data == "view_car")
async def view_car_handler(call: CallbackQuery):
    await call.message.answer("https://www.olx.uz/transport/legkovye-avtomobili/")
    await call.answer()


@router2.callback_query(F.data == "share_car")
async def share_car_handler(call: CallbackQuery):
    await call.message.answer("Do'stlaringizga yuboring: https://www.olx.uz/transport/legkovye-avtomobili/")
    await call.answer()


@router2.callback_query(F.data == "other_car")
async def other_car_handler(call: CallbackQuery, state: FSMContext):
    global car_name
    car_name = ""
    await state.clear()
    await call.message.answer("Mashina turini tanlang:", reply_markup=cars)
    await call.answer()