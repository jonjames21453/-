from maxapi.fsm import StatesGroup, State

class Registration(StatesGroup):
    name = State()
    portions = State()
    restrictions = State()

class Fridge(StatesGroup):
    products = State()
    time = State()
    choose_dish = State()
