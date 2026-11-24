#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        #print the plant informations
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")
        #for height--> {self.height:.1f} is possible too
    def grow(self) -> None:
        self.height += 0.8
    
    def age_growth(self) -> None:
        self.age += 1


def ft_plant_growth() -> None:
    total: int = 0
    plant = Plant("Cactus", 80.00, 45)
    print("=== Garden Plant Growth ===")
    plant.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        plant.grow()
        plant.age_growth()
        total += 0.8
        plant.show()
    print(f"Growth this week: {total}")


if __name__ == "__main__":
    ft_plant_growth()