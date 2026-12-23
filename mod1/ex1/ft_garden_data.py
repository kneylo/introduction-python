#!/usr/bin/env python3

#define a plant class and initialize a plant instance so each things for each object
class Plant:
	def __init__(self, name: str, height: int, age: int) -> None:
		self.name = name
		self.height = height
		self.age = age

	def show(self) -> None:
		#print the plant informations
		print(f"{self.name}: {self.height}cm, {self.age} days old")


def ft_garden_data() -> None:
	plants = [
		Plant("Rose", 25, 30),
		Plant("Sunflower", 80, 45),
		Plant("Cactus", 15, 120),
	]
	print("=== Garden Plant Registry ===")
	for plant in plants:
		plant.show()


if __name__ == "__main__":
	ft_garden_data()