import csv

menu = {"Tea": 60, "Coffee": 100, "Latte": 150}

def close_day(csv_file, menu):
    orders = []
    counts = {}
    not_on_menu = []
    revenue = 0

    # Read CSV and skip header
    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            orders.append(row[0].strip())

    # Count unique drinks
    unique_count = len(set(orders))

    # Count each drink
    for drink in orders:
        counts[drink] = counts.get(drink, 0) + 1

    # Find drinks not on menu
    for drink in counts:
        if drink not in menu:
            not_on_menu.append(drink)

    # Calculate revenue
    for drink, count in counts.items():
        if drink in menu:
            revenue += menu[drink] * count

    # Create immutable record
    record = ("Day 1", revenue)

    return orders, unique_count, counts, not_on_menu, record


orders, unique_count, counts, not_on_menu, record = close_day("orders.csv", menu)

print("Orders:", orders)
print("Unique drinks:", unique_count)
print("Counts:", counts)
print("Not on menu:", not_on_menu)
print("Day record:", record)