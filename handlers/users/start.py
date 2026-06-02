import requests
from aiogram import Router, types, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router()
@router.message(CommandStart(deep_link=True))
async def start(message: types.Message):
    await message.answer("O'zingiz yoqtirgan mashinani tanlang: /car")

@router.message(Command("start"))
async def start(message: Message):
    await message.answer("Salom👋🏻 \n"
                        "Bu botdan siz o'zingiz xohlagan mashinangizni topa olasiz!\n"
                         "Mashina bozori: /car")