from maxapi import Dispatcher
from maxapi.types import MessageCallback
from maxapi.fsm import FSMContext

from texts import WEEKLY_MENU_START, SUB_ENDED, PAYMENT_SUCCESS
from keyboards import main_menu_kb, subscription_kb
from database import has_access, set_subscription
from states import Fridge

dp = Dispatcher()

@dp.message_callback(payload="menu:fast")
@dp.message_callback(payload="menu:breakfast")
@dp.message_callback(payload="menu:budget")
@dp.message_callback(payload="menu:leftovers")
async def other_modes(event: MessageCallback, state: FSMContext):
    # Пока все ведут в тот же сценарий сбора продуктов
    # Позже можно сделать разные промпты
    await event.answer("Отлично! Напиши, какие продукты у тебя есть:")
    await state.set_state(Fridge.products)

@dp.message_callback(payload="menu:weekly")
async def weekly_menu(event: MessageCallback, state: FSMContext):
    await event.answer(WEEKLY_MENU_START)
    await event.answer("Напиши продукты, которые у тебя обычно есть дома, и я составлю меню на неделю.")
    await state.set_state(Fridge.products)  # временно используем тот же стейт

@dp.message_callback(payload="menu:sub")
async def show_subscription(event: MessageCallback):
    await event.answer(SUB_ENDED, attachments=[subscription_kb()])

@dp.message_callback(payload="sub:30")
@dp.message_callback(payload="sub:365")
async def process_subscription(event: MessageCallback):
    days = 30 if event.callback.payload == "sub:30" else 365
    # Здесь должна быть ссылка на оплату (ЮKassa / CloudPayments и т.д.)
    # Пока делаем ручную активацию для теста
    await set_subscription(event.from_user.id, days)
    await event.answer(PAYMENT_SUCCESS, attachments=[main_menu_kb()])
