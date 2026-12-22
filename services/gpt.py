import google.generativeai as genai
from config import GEMINI_API_KEY
from texts import SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

async def generate_dishes(products: str, portions: str, time: str, restrictions: str) -> str:
    prompt = f"""
Продукты у пользователя: {products}
Количество порций: {portions}
Доступное время: {time}
Ограничения / аллергии: {restrictions or "нет"}

Предложи ровно 3 разных блюда строго в формате, который указан в системном промпте.
"""
    response = model.generate_content(
        [SYSTEM_PROMPT, prompt],
        generation_config=genai.types.GenerationConfig(
            temperature=0.7,
            max_output_tokens=1200
        )
    )
    return response.text

async def generate_recipe(dish_name: str, products: str, portions: str, restrictions: str) -> str:
    prompt = f"""
Пользователь выбрал блюдо: {dish_name}
Продукты: {products}
Порции: {portions}
Ограничения: {restrictions or "нет"}

Дай подробный рецепт в следующем формате:

Отличный выбор!
Сегодня готовим: [Название]

⏱ Время приготовления: ...
🍽 Количество порций: ...

ЧТО НАМ ПОНАДОБИТСЯ:
- ...

ГОТОВИМ:
1. ...
2. ...
3. ...

СЕКРЕТ ОТ ПОВАРА:
...

Чем можно заменить ингредиенты:
...
"""
    response = model.generate_content(
        [SYSTEM_PROMPT, prompt],
        generation_config=genai.types.GenerationConfig(
            temperature=0.6,
            max_output_tokens=1500
        )
    )
    return response.text
