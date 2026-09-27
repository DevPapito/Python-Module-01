class Plant:
    def __init__(self, name: str, height: float, year: int) -> None:
        self.name: str = name
        self.height: float = height
        self.year: int = year

    def grow(self) -> float:
        growth_rate: float = 0.8
        self.height += growth_rate
        return growth_rate

    def age(self) -> None:
        self.year += 1

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height:.1f}cm, {self.year} days old")


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose0: Plant = Plant("rose", 25.0, 30)
    rose0.show()
    week_growth: float = 0.0

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        week_growth += rose0.grow()
        rose0.age()
        rose0.show()

    print(f"Growth this week: {week_growth:.1f}cm")


if __name__ == "__main__":
    main()