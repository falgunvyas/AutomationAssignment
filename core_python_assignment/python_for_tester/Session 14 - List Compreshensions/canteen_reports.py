#Session 14 - List Compreshensions Tasks

#1.Create 'canteen_reports.py' with a copy of your menu dictionary from 'canteen_orders.py' and one list comprehension that builds a list of the names, in capital letters, of the items costing ₹50 or less. Print the list. Hint: The pattern is `[expression for item in iterable if condition]`. Constraint: Do not use a for loop statement or append().</p>

#2.Add a comprehension with a conditional expression to 'canteen_reports.py' that labels every menu item 'Budget' (below ₹30), 'Regular' (₹30 to ₹59) or 'Premium' (₹60 and above) and prints 'item - label' for each. Hint: Put the conditional expression before the for, `[a if cond else b for x in y]`, and nest a second one for the third label.</p>

#3.Finish 'canteen_reports.py' with a weekly sales report: `sales` is a list of 5 daily lists, each with 4 integer counts for samosa, tea, sandwich and juice (include one day of all zeros). Use a nested comprehension to flatten it into one list and a second comprehension to give each day's total. Print both and paste the output as a comment.</p>

#coding

# Session 14: List Comprehensions Tasks

# Task 1: Copy of menu from canteen_orders.py
menu = {
    "Masala Tea": 15,
    "Samosa": 20,
    "Kachori": 25,
    "Vada Pav": 30,
    "Veg Sandwich": 45,
    "Paneer Roll": 65,
    "Masala Dosa": 75,
    "Cold Coffee": 80,
}

# Single list comprehension with filter condition (no for loop, no append)
affordable_items = [item.upper() for item, price in menu.items() if price <= 50]
print("Items costing ₹50 or less (UPPERCASE):", affordable_items)

# Task 2: List comprehension with nested conditional expression (ternary)
labeled_items = [
    f"{item} - {'Budget' if price < 30 else 'Regular' if price < 60 else 'Premium'}"
    for item, price in menu.items()
]
print("\nMenu Price Tiers:")
print("\n".join(labeled_items))

# Task 3: Weekly sales report (5 days x 4 items: samosa, tea, sandwich, juice)
sales = [
    [18, 25, 9, 12],   # Day 1
    [22, 30, 14, 10],  # Day 2
    [0, 0, 0, 0],      # Day 3 (all zeros)
    [15, 20, 11, 8],   # Day 4
    [26, 28, 13, 15],  # Day 5
]

# Nested comprehension to flatten into a single list
flattened_sales = [count for day in sales for count in day]

# Second comprehension to compute each day's total
daily_totals = [sum(day) for day in sales]

print("\nFlattened weekly sales:", flattened_sales)
print("Daily totals:", daily_totals)

