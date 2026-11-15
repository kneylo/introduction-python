#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        return print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

    
def ft_plant_factory() -> None:
    plants = [
        Plant("Rose", 25.00, 30),
        Plant("Oak", 200.00, 365),
        Plant("Cactus", 5.00, 90),
        Plant("Sunflower", 80.00, 45),
        Plant("Fern", 15.00, 120),
    ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created:", end=" ")
        plant.show()

if __name__ == "__main__":
    ft_plant_factory()