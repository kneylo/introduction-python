#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.00
        self._age = 0

        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print("Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print("Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age


def ft_garden_security() -> None:
    plant = Plant("Rose", 15.00, 10)
    print("=== Garden Security System ===")
    print(
        f"Plant created: {plant.name}: "
        f"{round(plant._height, 1)}cm, {plant._age} days old"
        )
    print()
    plant.set_height(25.00)
    plant.set_age(30)
    print(f"Height updated: {round(plant.get_height())}cm")
    print(f"Age updated: {plant.get_age()} days")
    print()
    plant.set_height(-1)
    plant.set_age(-1)
    print()
    print(
        f"Current state: {plant.name}: "
        f"{round(plant._height, 1)}cm, {plant._age} days old"
    )


if __name__ == "__main__":
    ft_garden_security()
