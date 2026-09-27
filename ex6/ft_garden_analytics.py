class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow: int = 0
            self._age: int = 0
            self._show: int = 0

        def show(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age, {self._show} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age
        self._stats: Plant.Stats = self.Stats()

    @staticmethod
    def is_more_a_year(date: int) -> bool:
        return date > 365

    @classmethod
    def create_plant(cls) -> "Plant":
        return cls(name="Unknown plant", height=0.0, age=0)

    def grow(self, day: int) -> None:
        self._stats._grow += 1
        self._height += 0.8 * day

    def age(self, day: int) -> None:
        self._stats._age += 1
        self._age += day

    def show(self) -> None:
        self._stats._show += 1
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

    def get_stats(self) -> "Plant.Stats":
        return self._stats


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


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int, color: str, seed: int
    ) -> None:
        super().__init__(name, height, age, color)
        self._seed: int = seed

    def grow(self, day: int) -> None:
        self._stats._grow += 1
        self._height += 1.5 * day

    def show(self) -> None:
        super().show()
        if not self._bloom:
            print(" Seeds: 0")
        else:
            print(f" Seed: {self._seed}")

    def set_seed(self, seed: int) -> None:
        self._seed = seed

    def get_seed(self) -> int:
        return self._seed


class Tree(Plant):
    _stats: "Tree.Stats"

    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade: int = 0

        def show(self) -> None:
            super().show()
            print(f" {self._shade} shade")

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter
        self._stats = self.Stats()

    def produce_shade(self) -> None:
        self._stats._shade += 1
        print(
            f"Tree {self._name.capitalize()} now produces a shade of "
            f"{self._height:.1f}cm long and {self._trunk_diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter:.1f}cm")

    def set_trunk_diameter(self, trunk_diameter: float) -> None:
        self._trunk_diameter = trunk_diameter

    def get_trunk_diameter(self) -> float:
        return self._trunk_diameter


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
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_more_a_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_more_a_year(400)}\n")

    print("=== Flower")
    flower0: Flower = Flower("rose", 15.0, 10, "red")
    flower0.show()
    print(f"[statistics for {flower0.get_name().capitalize()}]")
    flower0.get_stats().show()
    print(f"[asking the {flower0.get_name()} to grow and bloom]")
    flower0.bloom()
    flower0.grow(10)
    flower0.show()
    print(f"[statistics for {flower0.get_name().capitalize()}]")
    flower0.get_stats().show()
    print("\n")

    print("=== Tree")
    tree0: Tree = Tree("oak", 200.0, 365, 5.0)
    tree0.show()
    print(f"[statistics for {tree0.get_name().capitalize()}]")
    tree0.get_stats().show()
    print(f"[asking the {tree0.get_name()} to produce shade]")
    tree0.produce_shade()
    print(f"[statistics for {tree0.get_name().capitalize()}]")
    tree0.get_stats().show()
    print("\n")

    print("=== Seed")
    seed0: Seed = Seed("sunflower", 80.0, 45, "yellow", 42)
    seed0.show()
    print(f"[make {seed0.get_name()} grow, age and bloom]")
    seed0.grow(20)
    seed0.age(20)
    seed0.bloom()
    seed0.show()
    print(f"[statistics for {seed0.get_name().capitalize()}]")
    seed0.get_stats().show()
    print("\n")

    print("=== Anonymous")
    anonymous0: Plant = Plant.create_plant()
    anonymous0.show()
    print(f"[statistics for {anonymous0.get_name().capitalize()}]")
    anonymous0.get_stats().show()


if __name__ == "__main__":
    main()