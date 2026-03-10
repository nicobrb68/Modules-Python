

def ft_count_harvest_recursive(day: int = None, count: int = 1) -> None:
    if (day is None):
        day = int(input("Days until harvest: "))
    if (day != 0):
        print("Day", count)
    if (count == day or day == 0):
        print("Harvest time!")
    else:
        ft_count_harvest_recursive(day, count + 1)
