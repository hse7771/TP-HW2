# Recipe Manager

Консольная основа для управления рецептами: ингредиенты, рецепты, масштабирование порций, диетические рецепты и итоговый список покупок.

## Установка

```bash
git clone https://github.com/hse7771/TP-HW2.git
cd HW2
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Использование

Классы находятся в файле `recipes.py`:

```python
from recipes import Ingredient, Recipe, ShoppingList

recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
shopping_list = ShoppingList()
shopping_list.add_recipe(recipe, 2)

for ingredient in shopping_list.get_list():
    print(ingredient)
```

Запуск тестов:

```bash
pytest
```

## Автор

ФИО и учебная группа: Бухтеев Кирилл Алексеевич ББИ2507.
