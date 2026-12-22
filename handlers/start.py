from maxapi import Dispatcher
from maxapi.types import MessageCreated, MessageCallback, BotStarted
from maxapi.fsm import FSMContext

from states import Registration
from texts import WELCOME, ASK_NAME, ASK_PORTIONS, ASK_RESTRICTIONS, MAIN_MENU
from keyboards import portions_kb, main_menu_kb
from database import save_user, get_user

dp = Dispatcher()

@dp.bot_started()
@dp.message_created()
async def start_handler(event: MessageCreated | BotStarted, state: FSMContext):
    user_id = event.from_user.id if hasattr(event, "from_user") else event.user.user_id
    await state.clear()
    
    user = await get_user(user_id)
    if user and user.get("name"):
        await event.answer(MAIN_MENU, attachments=[main_menu_kb()])
        return

    await event.answer(WELCOME)
    await event.answer(ASK_NAME)
    await state.set_state(Registration.name)

@dp.message_created(Registration.name)
async def process_name(event: MessageCreated, state: FSMContext):
    name = event.message.body.text.strip()
    await state.update_data(name=name)
    await save_user(event.from_user.id, name=name)
    
    text = ASK_PORTIONS.format(name=name)
    await event.answer(text, attachments=[portions_kb()])
    await state.set_state(Registration.portions)

@dp.message_callback(Registration.portions)
async def process_portions(event: MessageCallback, state: FSMContext):
    payload = event.callback.payload
    portions = payload.split(":")[1]
    await state.update_data(portions=portions)
    await save_user(event.from_user.id, portions=portions)
    
    await event.answer(ASK_RESTRICTIONS)
    await state.set_state(Registration.restrictions)

@dp.message_created(Registration.restrictions)
async def process_restrictions(event: MessageCreated, state: FSMContext):
from database import set_free_period
from texts import FREE_DAYS

# ... внутри process_restrictions после save_user:
await set_free_period(event.from_user.id, 7)
await event.answer(FREE_DAYS)
await event.answer(MAIN_MENU, attachments=[main_menu_kb()]) 
    restrictions = event.message.body.text.strip()
    await state.update_data(restrictions=restrictions)
    await save_user(event.from_user.id, restrictions=restrictions)
    
    await state.clear()
    await event.answer(MAIN_MENU, attachments=[main_menu_kb()])
