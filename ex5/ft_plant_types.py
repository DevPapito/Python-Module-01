#!/usr/bin/env python3

class Plant():
	def __init__(self, name, height, age):
		self._name = name
		self._height = height
		self._age = age
	def show(self):
		return f"{self._name.capitalize()}: {self._height:.1f}cm, {self._age} days old"
	def grow(self):
		self._height += 0.8
	def age(self):
		self._age += 1
	def set_name(self, name):
		self._name = name
	def get_name(self):
		return self._name
	def set_height(self, height):
		if height < 0:
			return f"{self._name.capitalize()}: Error, height can't be negative"
		self._height = height
	def get_height(self):
		return self._height
	def set_age(self, age):
		if age < 0:
			return f"{self._name.capitalize()}: Error, age can't be negative"
		self._age = age
	def get_age(self):
		return self._age

class Flower(Plant):
	def __init__(self, name, height, age, color):
		super().__init__(name, height, age)
		self._color = color
		self._bloom = False
	def bloom(self):
		if not self._bloom:
			self._bloom = True
			return f"{self._name.capitalize()} has not bloomed yet"
		return f"{self._name.capitalize()} is blooming beautifully!"
	def set_color(self, color):
		self._color = color
	def get_color(self):
		return self._color
	def show(self):
		string = super().show()
		return f"{string} color: {self._color}"

class Tree(Plant):
	def __init__(self, name, height, age, trunk_diameter):
		super().__init__(name, height, age)
		self._trunk_diameter = trunk_diameter
	def produce_shade(self):
		return f"Tree {self._name.capitalize()} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide."
	def set_trunk_diameter(self, trunk_diameter):
		self._trunk_diameter = trunk_diameter
	def get_trunk_diameter(self):
		return self._trunk_diameter
	def show(self):
		string = super().show()
		return f"{string} trunk diameter: {self._trunk_diameter}cm"

class Vegetable(Plant):
	def __init__(self, name, height, age, harvest_season, nutrional_value):
		super().__init__(name, height, age)
		self._harvest_season = harvest_season
		self._nutrional_value = nutrional_value
	def set_harvest_season(self, harvest_season):
		self._harvest_season = harvest_season
	def get_harvest_season(self):
		return self._harvest_season
	def set_nutrional_value(self, nutrional_value):
		self._nutrional_value = nutrional_value
	def get_nutrional_value(self):
		return self._nutrional_value
	def show(self):
		string = super().show()
		return f"{string} harvest season: {self._harvest_season.capitalize()} nutritional value: {self._nutrional_value}"
	def grow(self):
		self._height += 2.1
		self.age()
		self._nutrional_value += 1

if __name__ == '__main__':
	print("=== Garden Plant Types ===")

	flower0 = Flower("rose", 15.0, 10, "red")
	tree0 = Tree("oak", 200.0, 365, 5.0)
	vegetable0 = Vegetable("tomato", 5.0, 10, "april", 0)

	print("=== Flower")
	print(flower0.show())
	print(flower0.bloom())
	print("[asking the rose to bloom]")
	print(flower0.show())
	print(flower0.bloom())
	print(" ")
	print("=== Tree")
	print(tree0.show())
	print("[asking the oak to produce shade]")
	print(tree0.produce_shade())
	print(" ")
	print("=== Vegetable")
	print(vegetable0.show())
	print("[make tomato grow and age for 20 days]")
	for i in range(1, 21):
		vegetable0.grow()
	print(vegetable0.show())

