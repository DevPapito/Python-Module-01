#!/usr/bin/env python3

class Plant():
	def __init__(self, name, height, day):
		self._name = name
		self._height = height
		self._day = day
	def show(self):
		print(f"{self._name.capitalize()}: {self._height:.1f}cm, {self._day} days old")
	def grow(self):
		self._height += 0.8
	def age(self):
		self._day += 1

if __name__ == '__main__':
	rose0 = Plant("rose", 25.0, 30)
	print("=== Garden Plant Growth ===")
	rose0.show()
	growth = 0.0
	for i in range(1, 8):
		print(f"=== Day {i} ===")
		growth += 0.8
		rose0.grow()
		rose0.age()
		rose0.show()
	print(f"Growth this week: {growth}cm")

