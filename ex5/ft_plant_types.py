class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def grow(self) -> None:
        self._height += 2.1

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self._height:.1f}cm, {self._age} days old")

    def set_name(self, name: str) -> None:
        self._name = name

    def get_name(self) -> str:
        return self._name

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name.capitalize()}: Error, age can't be negative")
            return
        self._age = age

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name.capitalize()}: Error, height can't be negative")
            return
        self._height = height

    def get_height(self) -> float:
        return self._height


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloom: bool = False

    def bloom(self) -> None:
        if not self._bloom:
            self._bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if not self._bloom:
            print(f" {self._name.capitalize()} has not bloomed yet")
            return
        print(f" {self._name.capitalize()} is blooming beautifully!")

    def set_color(self, color: str) -> None:
        self._color = color

    def get_color(self) -> str:
        return self._color


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name.capitalize()} now produces a shade of "
            f"{self._height:.1f}cm long and {self._trunk_diameter:.1f}cm wide."
        )

    def set_trunk_diameter(self, trunk_diameter: float) -> None:
        self._trunk_diameter = trunk_diameter

    def get_trunk_diameter(self) -> float:
        return self._trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: float,
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season: str = harvest_season
        self._nutritional_value: float = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season.capitalize()}")
        print(f" Nutritional value: {round(self._nutritional_value)}")

    def set_harvest_season(self, harvest_season: str) -> None:
        self._harvest_season = harvest_season

    def get_harvest_season(self) -> str:
        return self._harvest_season

    def set_nutritional_value(self, nutritional_value: float) -> None:
        self._nutritional_value = nutritional_value

    def get_nutritional_value(self) -> float:
        return self._nutritional_value


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower0: Flower = Flower("rose", 15.0, 10, "red")
    flower0.show()
    flower0.bloom()
    print(f"[asking the {flower0.get_name()} to bloom]")
    flower0.show()
    print("\n")

    print("=== Tree")
    tree0: Tree = Tree("oak", 200.0, 365, 5.0)
    tree0.show()
    print(f"[asking the {tree0.get_name()} to produce shade]")
    tree0.produce_shade()
    print("\n")

    print("=== Vegetable")
    vegetable0: Vegetable = Vegetable("tomato", 5.0, 10, "april", 0.0)
    vegetable0.show()
    print(f"[make {vegetable0.get_name()} grow and age for 20 days]")

    for _ in range(20):
        vegetable0.grow()
        vegetable0.age()

    vegetable0.set_nutritional_value(20.0)
    vegetable0.show()


if __name__ == "__main__":
    main()