class Plant:
    name: str
    height: float
    age_days: int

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
    print("=== Garden Plant Growth ===")
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age_days = 30
    rose.show()
    initial_height = rose.height
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow(0.8)
        rose.age(1)
        rose.show()
    total_growth = rose.height - initial_height
    print(f"Growth this week: {round(total_growth, 1)}cm")
