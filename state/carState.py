from aiogram.fsm.state import State, StatesGroup

class CarState(StatesGroup):
    car_name = State()

class FeatureState(StatesGroup):
    car_feature = State()

