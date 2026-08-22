#!/usr/bin/env python3

class Plant():
	def __init__(self, name, height, day):
		self._name = name
		self._height = height
		self._day = day
	def show(self):
		return f"{self._name.capitalize()}: {self._height:.1f}cm, {self._day} days old"
	def grow(self):
		self._height += 0.8
	def age(self):
		self._day += 1

if __name__ == '__main__':
	names = ["rose", "oak", "cactus", "sunflower", "fern"]
	heights = [25.0, 200.0, 5.0, 80.0, 15.0]
	days = [30, 365, 90, 45, 120]
	print("=== Plant Factory Output ===")
	for i in range(0, 5):
		dummy = Plant(names[i], heights[i], days[i])
		print(f"Created: {dummy.show()}")
	dummy = None
