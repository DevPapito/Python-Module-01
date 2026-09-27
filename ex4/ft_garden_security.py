class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def show(self) -> str:
        return f"{self._name.capitalize()}: {self._height:.1f}cm, {self._age} days old"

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


def main() -> None:
    print("=== Garden Security System ===")
    rose0: Plant = Plant("rose", 15.0, 10)

    print(f"Plant created: {rose0.show()}\n")

    rose0.set_height(25.0)
    print("Height updated: 25.0cm")

    rose0.set_age(30)
    print("Age updated: 30 days\n")

    rose0.set_height(-100.0)
    print("Height update rejected")

    rose0.set_age(-100)
    print("Age update rejected\n")

    print(f"Current state: {rose0.show()}")


if __name__ == "__main__":
    main()