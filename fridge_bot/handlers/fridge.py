from maxapi import Dispatcher
from maxapi.types import MessageCreated, MessageCallback
from maxapi.fsm import FSMContext

from states import Fridge
from texts import FRIDGE_START, ASK_TIME
from keyboards import time_kb, dishes_kb, main_menu_kb
from services.gpt import generate_dishes, generate_recipe
from database import get_user

dp = Dispatcher()

@dp.message_callback(payload="menu:fridge")
async def start_fridge(event: MessageCallback, state: FSMContext):
    await event.answer(FRIDGE_START)
    await state.set_state(Fridge.products)

@dp.message_created(Fridge.products)
async def process_products(event: MessageCreated, state: FSMContext):
    products = event.message.body.text.strip()
    await state.update_data(products=products)
    await event.answer(ASK_TIME, attachments=[time_kb()])
    await state.set_state(Fridge.time)

@dp.message_callback(Fridge.time)
async def process_time(event: MessageCallback, state: FSMContext):
    time_map = {
        "time:15": "10–15 минут",
        "time:30": "до 30 минут",
        "time:45": "до 45 минут",
        "time:any": "время не ограничено"
    }
    time_value = time_map.get(event.callback.payload, "до 30 минут")
    data = await state.get_data()
    products = data.get("products", "")
    
    user = await get_user(event.from_user.id)
    portions = user.get("portions", "2") if user else "2"
    restrictions = user.get("restrictions", "нет") if user else "нет"

    await event.answer("Секунду, смотрю, что можно приготовить...")
    
    try:
        dishes_text = await generate_dishes(products, portions, time_value, restrictions)
        await state.update_data(last_dishes=dishes_text, products=products)
        await event.answer(dishes_text, attachments=[dishes_kb()])
        await state.set_state(Fridge.choose_dish)
    except Exception as e:
        await event.answer("Что-то пошло не так с генерацией. Попробуй ещё раз чуть позже.")
        print(e)

@dp.message_callback(Fridge.choose_dish)
async def choose_dish(event: MessageCallback, state: FSMContext):
    payload = event.callback.payload
    data = await state.get_data()
    
    if payload == "dish:more":
        await event.answer("Хорошо, придумаю ещё варианты. Напиши продукты заново или нажми «Из холодильника» в меню.")
        await state.clear()
        return

    # Упрощённо берём название из предыдущего ответа (в реальном боте лучше парсить)
    await event.answer("Готовлю подробный рецепт...")
    
    user = await get_user(event.from_user.id)
    products = data.get("products", "")
    portions = user.get("portions", "2") if user else "2"
    restrictions = user.get("restrictions", "нет") if user else "нет"

    # Здесь можно улучшить парсинг названия блюда
    dish_name = "Выбранное блюдо"
    
    try:
        recipe = await generate_recipe(dish_name, products, portions, restrictions)
        await event.answer(recipe)
        await event.answer("Что будем делать дальше?", attachments=[main_menu_kb()])
        await state.clear()
    except Exception as e:
        await event.answer("Не удалось получить рецепт. Попробуй ещё раз.")
        print(e)
