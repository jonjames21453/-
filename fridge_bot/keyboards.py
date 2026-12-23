def main_menu_kb():
    builder = InlineKeyboardBuilder()
    builder.row(CallbackButton(text="🥘 Из холодильника", payload="menu:fridge"))
    builder.row(CallbackButton(text="⏱ Ужин за 15 минут", payload="menu:fast"))
    builder.row(CallbackButton(text="🍳 Завтрак", payload="menu:breakfast"))
    builder.row(CallbackButton(text="💰 Бюджетный рецепт", payload="menu:budget"))
    builder.row(CallbackButton(text="♻️ Из остатков", payload="menu:leftovers"))
    builder.row(CallbackButton(text="📅 Меню на неделю", payload="menu:weekly"))
    builder.row(CallbackButton(text="💎 Подписка", payload="menu:sub"))
    return builder.as_markup()

def rate_kb():
    builder = InlineKeyboardBuilder()
    builder.row(
        CallbackButton(text="1", payload="rate:1"),
        CallbackButton(text="2", payload="rate:2"),
        CallbackButton(text="3", payload="rate:3"),
        CallbackButton(text="4", payload="rate:4"),
        CallbackButton(text="5", payload="rate:5"),
    )
    return builder.as_markup()

def subscription_kb():
    builder = InlineKeyboardBuilder()
    builder.row(CallbackButton(text="399 ₽ — 30 дней", payload="sub:30"))
    builder.row(CallbackButton(text="990 ₽ — 365 дней", payload="sub:365"))
    return builder.as_markup()
