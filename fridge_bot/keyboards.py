from maxapi.types import CallbackButton
from maxapi.utils.inline_keyboard import InlineKeyboardBuilder

def portions_kb():
    builder = InlineKeyboardBuilder()
    builder.row(CallbackButton(text="Только для меня", payload="portions:1"))
    builder.row(CallbackButton(text="На двоих", payload="portions:2"))
    builder.row(CallbackButton(text="Семья 3–4 человека", payload="portions:3-4"))
    builder.row(CallbackButton(text="Большая семья", payload="portions:big"))
    return builder.as_markup()

def main_menu_kb():
    builder = InlineKeyboardBuilder()
    builder.row(CallbackButton(text="🥘 Из холодильника", payload="menu:fridge"))
    builder.row(CallbackButton(text="⏱ Ужин за 15 минут", payload="menu:fast"))
    builder.row(CallbackButton(text="🍳 Завтрак", payload="menu:breakfast"))
    builder.row(CallbackButton(text="💰 Бюджетный рецепт", payload="menu:budget"))
    return builder.as_markup()

def time_kb():
    builder = InlineKeyboardBuilder()
    builder.row(CallbackButton(text="10–15 минут", payload="time:15"))
    builder.row(CallbackButton(text="До 30 минут", payload="time:30"))
    builder.row(CallbackButton(text="До 45 минут", payload="time:45"))
    builder.row(CallbackButton(text="Время не ограничено", payload="time:any"))
    return builder.as_markup()

def dishes_kb():
    builder = InlineKeyboardBuilder()
    builder.row(CallbackButton(text="Первый рецепт", payload="dish:1"))
    builder.row(CallbackButton(text="Второй рецепт", payload="dish:2"))
    builder.row(CallbackButton(text="Третий рецепт", payload="dish:3"))
    builder.row(CallbackButton(text="Ещё варианты", payload="dish:more"))
    return builder.as_markup()
