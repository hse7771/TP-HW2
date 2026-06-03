from __future__ import annotations

from numbers import Real


class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str) -> None:
        self.name = name
        self.unit = unit
        self.quantity = quantity

    @property
    def quantity(self) -> float:
        return self._quantity

    @quantity.setter
    def quantity(self, value: float) -> None:
        try:
            quantity = float(value)
        except (TypeError, ValueError):
            raise ValueError("Количество должно быть положительным") from None

        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")

        self._quantity = quantity

    def __str__(self) -> str:
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self) -> str:
        return f"Ingredient({self.name!r}, {self.quantity!r}, {self.unit!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Ingredient):
            return False

        return self.name == other.name and self.unit == other.unit


class Recipe:
    def __init__(self, title: str, ingredients: list[Ingredient] | None = None) -> None:
        self.title = title
        self.ingredients: list[Ingredient] = []

        if ingredients is not None:
            for ingredient in ingredients:
                self.add_ingredient(ingredient)

    def add_ingredient(self, ingredient: Ingredient) -> None:
        for existing_ingredient in self.ingredients:
            if existing_ingredient == ingredient:
                existing_ingredient.quantity += ingredient.quantity
                return

        self.ingredients.append(
            Ingredient(ingredient.name, ingredient.quantity, ingredient.unit)
        )

    @staticmethod
    def is_valid_ratio(ratio: object) -> bool:
        return isinstance(ratio, Real) and not isinstance(ratio, bool) and ratio > 0

    def scale(self, ratio: float) -> "Recipe":
        if not self.is_valid_ratio(ratio):
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        scaled_ingredients = [
            Ingredient(ingredient.name, ingredient.quantity * ratio, ingredient.unit)
            for ingredient in self.ingredients
        ]

        return Recipe(self.title, scaled_ingredients)

    def __len__(self) -> int:
        return len(self.ingredients)

    def __str__(self) -> str:
        if not self.ingredients:
            return self.title

        ingredients = "\n".join(f"- {ingredient}" for ingredient in self.ingredients)
        return f"{self.title}\n{ingredients}"
