class Plant:
    def __init__(self, name: str, height: float, year: int) -> None:
        self.name: str = name
        self.height: float = height
        self.year: int = year

    def grow(self) -> float:
        growth_increment: float = 0.8
        self.height += growth_increment
        return growth_increment

    def age(self) -> None:
        self.year += 1

    def show(self) -> str:
        return f"{self.name.capitalize()}: {self.height:.1f}cm, {self.year} days old"


def main() -> None:
    print("=== Plant Factory Output ===")
    plants: list[Plant] = [
        Plant("rose", 25.0, 30),
        Plant("oak", 200.0, 365),
        Plant("cactus", 5.0, 90),
        Plant("sunflower", 80.0, 45),
        Plant("fern", 15.0, 120),
    ]
    for plant in plants:
        print(f"Created: {plant.show()}")


if __name__ == "__main__":
    main()