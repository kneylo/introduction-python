#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0
        self._age = 0

        self.set_height(height)
        self.set_age(age)

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

    def set_height(self, height):
        if height < 0:
            print("Error, height can't be negative")
            print("Height update rejected")
        else:
            self_height = height
        
    def set_age(self, age):
        if age < 0:
            print("Error, age can't be negative")
            print("Age update rejected")
        else:
            self_age = age


def ft_garden_security() -> None:
    plant = Plant("Rose", 15.00, 10)
    print("=== Garden Security System ===")
    print(f"Plant created: {plant.name}: {round(plant.height, 1)}cm, {plant.age} days old")
