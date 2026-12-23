#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self) -> None:
        self.height += 0.8
    
    def age_more(self) -> None:
        self.age_more += 1

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

    
def ft_plant_factory() -> None:
    plants = [
        Plant("Rose", 25.00, 30),
        Plant("Oak", 200.00, 365),
        Plant("Cactus", 5.00, 90),
        Plant("Sunflower", 80.00, 45),
        Plant("Fern", 15.00, 120)
    ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created:", end=" ")
        plant.show()

if __name__ == "__main__":
    ft_plant_factory()