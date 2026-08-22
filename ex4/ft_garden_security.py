#!/usr/bin/env python3

class Plant():
	def __init__(self, name, height, age):
		self._name = name
		self._height = height
		self._age = age
	def show(self):
		return f"{self._name.capitalize()}: {self._height:.1f}cm, {self._age} days old"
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

if __name__ == '__main__':
	print("=== Garden Security System ===")
	rose0 = Plant("rose", 15.0, 10)
	print(f"Plant created: {rose0.show()}")
	print(" ")
	print("Height updated: 25cm")
	rose0.set_height(rose0.get_height() + 10)
	print("Age updated: 30 days")
	rose0.set_age(rose0.get_age() + 20)
	print("\n")
	print(f"{rose0.set_height( -42)}")
	print("Height updated rejected")
	print(f"{rose0.set_age( -42)}")
	print("Age updated rejected")
	print("\n")
	print(f"Current state: {rose0.show()}")

