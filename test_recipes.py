import pytest

from recipes import DietaryRecipe, Ingredient, Recipe, ShoppingList


def ingredient_tuples(ingredients):
    return [
        (ingredient.name, ingredient.quantity, ingredient.unit)
        for ingredient in ingredients
    ]


def find_ingredient(ingredients, name, unit):
    for ingredient in ingredients:
        if ingredient.name == name and ingredient.unit == unit:
            return ingredient

    raise AssertionError(f"Ингредиент {name!r} в {unit!r} не найден")


def test_ingredient_creation_and_quantity_property():
    ingredient = Ingredient("Мука", 500, "г")

    assert ingredient.name == "Мука"
    assert ingredient.quantity == 500.0
    assert ingredient.unit == "г"

    ingredient.quantity = "250"

    assert ingredient.quantity == 250.0

    with pytest.raises(ValueError, match="Количество должно быть положительным"):
        Ingredient("Мука", 0, "г")


def test_ingredient_str_repr_and_eq():
    ingredient = Ingredient("Мука", 500, "г")

    assert str(ingredient) == "Мука: 500.0 г"
    assert repr(ingredient) == "Ingredient('Мука', 500.0, 'г')"
    assert ingredient == Ingredient("Мука", 1000, "г")
    assert ingredient != Ingredient("Сахар", 500, "г")
    assert ingredient != Ingredient("Мука", 500, "кг")


def test_recipe_creation():
    ingredients = [Ingredient("Мука", 500, "г"), Ingredient("Вода", 300, "мл")]
    recipe = Recipe("Тесто", ingredients)

    assert recipe.title == "Тесто"
    assert ingredient_tuples(recipe.ingredients) == [
        ("Мука", 500.0, "г"),
        ("Вода", 300.0, "мл"),
    ]


def test_recipe_add_ingredient_merges_duplicates():
    recipe = Recipe("Тесто")

    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe.add_ingredient(Ingredient("Мука", 200, "г"))
    recipe.add_ingredient(Ingredient("Мука", 1, "кг"))

    assert len(recipe) == 2
    assert find_ingredient(recipe.ingredients, "Мука", "г").quantity == 700.0
    assert find_ingredient(recipe.ingredients, "Мука", "кг").quantity == 1.0


def test_recipe_scale_returns_new_recipe_and_keeps_original():
    recipe = Recipe(
        "Тесто",
        [Ingredient("Мука", 500, "г"), Ingredient("Вода", 300, "мл")],
    )

    scaled_recipe = recipe.scale(2)

    assert isinstance(scaled_recipe, Recipe)
    assert scaled_recipe is not recipe
    assert ingredient_tuples(scaled_recipe.ingredients) == [
        ("Мука", 1000.0, "г"),
        ("Вода", 600.0, "мл"),
    ]
    assert ingredient_tuples(recipe.ingredients) == [
        ("Мука", 500.0, "г"),
        ("Вода", 300.0, "мл"),
    ]

    with pytest.raises(ValueError):
        recipe.scale(0)


def test_recipe_len_and_ratio_validation():
    recipe = Recipe("Тесто", [Ingredient("Мука", 500, "г")])

    assert len(recipe) == 1
    assert Recipe.is_valid_ratio(1.5)
    assert not Recipe.is_valid_ratio(0)
    assert not Recipe.is_valid_ratio("2")
    assert not Recipe.is_valid_ratio(True)


def test_dietary_recipe_scale_keeps_type_and_diet_type():
    recipe = DietaryRecipe("Салат", "веган", [Ingredient("Огурец", 100, "г")])

    scaled_recipe = recipe.scale(3)

    assert isinstance(scaled_recipe, DietaryRecipe)
    assert scaled_recipe.diet_type == "веган"
    assert find_ingredient(scaled_recipe.ingredients, "Огурец", "г").quantity == 300.0
    assert str(recipe).startswith("[веган] Салат")


def test_shopping_list_add_recipe_and_validates_portions():
    recipe = Recipe(
        "Тесто",
        [Ingredient("Мука", 500, "г"), Ingredient("Вода", 300, "мл")],
    )
    shopping_list = ShoppingList()

    shopping_list.add_recipe(recipe, 2)

    assert ingredient_tuples(shopping_list.get_list()) == [
        ("Вода", 600.0, "мл"),
        ("Мука", 1000.0, "г"),
    ]

    with pytest.raises(ValueError, match="Количество порций должно быть положительным"):
        shopping_list.add_recipe(recipe, 0)


def test_shopping_list_remove_recipe():
    dough = Recipe("Тесто", [Ingredient("Мука", 500, "г")])
    sauce = Recipe("Соус", [Ingredient("Томаты", 200, "г")])
    shopping_list = ShoppingList()
    shopping_list.add_recipe(dough, 1)
    shopping_list.add_recipe(sauce, 1)

    shopping_list.remove_recipe("Тесто")

    assert ingredient_tuples(shopping_list.get_list()) == [("Томаты", 200.0, "г")]

    shopping_list.remove_recipe("Несуществующий рецепт")

    assert ingredient_tuples(shopping_list.get_list()) == [("Томаты", 200.0, "г")]


def test_shopping_list_get_list_merges_and_sorts_ingredients():
    pancakes = Recipe(
        "Блины",
        [Ingredient("Мука", 500, "г"), Ingredient("Молоко", 300, "мл")],
    )
    pizza = Recipe(
        "Пицца",
        [Ingredient("Мука", 200, "г"), Ingredient("Сыр", 100, "г")],
    )
    shopping_list = ShoppingList()

    shopping_list.add_recipe(pancakes, 1)
    shopping_list.add_recipe(pizza, 1)
    result = shopping_list.get_list()

    assert [ingredient.name for ingredient in result] == ["Молоко", "Мука", "Сыр"]
    assert find_ingredient(result, "Мука", "г").quantity == 700.0


def test_shopping_list_add_combines_lists_without_mutating_sources():
    pancakes = Recipe("Блины", [Ingredient("Мука", 500, "г")])
    pizza = Recipe("Пицца", [Ingredient("Мука", 200, "г"), Ingredient("Сыр", 100, "г")])
    first_list = ShoppingList()
    second_list = ShoppingList()
    first_list.add_recipe(pancakes, 1)
    second_list.add_recipe(pizza, 2)
    first_before = ingredient_tuples(first_list.get_list())
    second_before = ingredient_tuples(second_list.get_list())

    combined_list = first_list + second_list

    assert ingredient_tuples(combined_list.get_list()) == [
        ("Мука", 900.0, "г"),
        ("Сыр", 200.0, "г"),
    ]

    combined_list.remove_recipe("Блины")

    assert ingredient_tuples(first_list.get_list()) == first_before
    assert ingredient_tuples(second_list.get_list()) == second_before
