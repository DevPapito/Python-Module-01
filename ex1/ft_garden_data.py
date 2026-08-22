#!/usr/bin/env python3

class Plant():
	def __init__(self, name, height, age):
		self._name = name
		self._height = height
		self._age = age
	def show(self):
		print(f"{self._name.capitalize()}: {self._height}cm, {self._age} days old")

if __name__ == '__main__':
	plants = [
				Plant("rose", 25, 30),
				Plant("Sunflower", 80, 45),
				Plant("Cactus", 15, 120)
			]
	for plant in plants:
		plant.show()
