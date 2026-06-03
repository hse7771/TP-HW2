from __future__ import annotations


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
