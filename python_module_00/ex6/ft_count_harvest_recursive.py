def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def count(current, total):
        if current > total:
            return
        print(f"Day {current}")
        count(current + 1, total)

    count(1, days)
    print("Harvest time!")
