class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self.age_days = age_days
        self.height = height

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{round(self.height, 1)}cm, "
            f"{self.age_days} days old"
        )

    def grow(self, amount: float) -> None:
        self.height += amount

    def age(self, amount: int) -> None:
        self.age_days += amount


if __name__ == "__main__":
    print("=== Plant Factory Output ===")

    rose = Plant("Rose", 25.0, 30)
    print("Created: ", end="")
    rose.show()

    oak = Plant("Oak", 200.0, 365)
    print("Created: ", end="")
    oak.show()

    cactus = Plant("Cactus", 5.0, 90)
    print("Created: ", end="")
    cactus.show()

    sunflower = Plant("Sunflower", 80.0, 45)
    print("Created: ", end="")
    sunflower.show()

    fern = Plant("Fern", 15.0, 120)
    print("Created: ", end="")
    fern.show()
