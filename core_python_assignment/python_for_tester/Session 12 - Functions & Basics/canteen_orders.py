#Session 12 - Functions & Basics

#1.Create 'canteen_orders.py' with a dictionary `menu` of 8 fictional canteen items and prices (₹10 to ₹80), and write a function `show_menu(menu)` that prints them as aligned rows. Call it at the bottom of the file. Hint: Define the function above the line that calls it, because Python reads the file from top to bottom. Constraint: Do not use classes.</p>

#2.Write `calculate_total(order, menu)` in 'canteen_orders.py'. The `order` is a dictionary of item name to quantity; the function returns the sum of price times quantity and skips items not on the menu. Test with {'Samosa': 3, 'Tea': 2, 'Burger': 1} and print the result. Hint: Use `return`, not `print`, inside the function so the value can be reused.</p>

#3.Write `apply_discount(total)` in 'canteen_orders.py' with a docstring: it returns the total minus ₹15 when the total is at least ₹200, otherwise the total unchanged. Call it with the result of `calculate_total` for one small order and one large order, and print both results. Hint: Use `help(apply_discount)` to check that your docstring shows.</p>

#4.Finish 'canteen_orders.py' with `take_order(menu)` that asks for an item and quantity repeatedly until the user types 'done', rejects items not on the menu, and returns the order dictionary. The main flow shows the menu, takes the order, and prints total, discount and payable. Test with 3 items, the unknown item 'Pizza', and an empty order that prints 'No items ordered'.</p>

#coding


# Task 1: Dictionary of 8 fictional canteen items and prices (₹10 to ₹80)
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


def show_menu(menu_items):
    """Print canteen menu items and prices in aligned rows."""
    print("\n=== Canteen Menu ===")
    print(f"{'Item':<18} {'Price':>8}")
    print("-" * 27)
    for item, price in menu_items.items():
        print(f"{item:<18} ₹{price:>7}")


# Task 2: Calculate order total and skip items not on the menu
def calculate_total(order, menu_items):
    """Return the total for an order dict, skipping unknown items."""
    total = 0
    for item, quantity in order.items():
        price = menu_items.get(item)
        if price is None:
            continue
        total += price * quantity
    return total


# Task 3: Apply discount with docstring
def apply_discount(total):
    """Return total minus ₹15 when total is at least ₹200, else unchanged."""
    if total >= 200:
        return total - 15
    return total


# Task 4: Interactive order loop
def take_order(menu_items):
    """Prompt repeatedly for item and quantity until 'done', returning order dict."""
    order = {}
    while True:
        item = input("Enter item name (or 'done' to finish): ").strip()
        if item.lower() == "done":
            break

        if item not in menu_items:
            print(f"'{item}' is not on the menu. Please choose from the menu.")
            continue

        raw_qty = input(f"Enter quantity for {item}: ").strip()
        if not raw_qty.isdigit() or int(raw_qty) <= 0:
            print("Enter a valid positive whole number for quantity.")
            continue

        qty = int(raw_qty)
        order[item] = order.get(item, 0) + qty

    return order


def run_demo_checks():
    """Run Task 2 and Task 3 checks so standalone tests are clear."""
    sample_order = {"Samosa": 3, "Tea": 2, "Burger": 1}
    sample_total = calculate_total(sample_order, menu)
    print(f"\nSample order {sample_order} total (skips unknown): ₹{sample_total}")

    small_order = {"Masala Tea": 2, "Samosa": 2}       # ₹70 (< ₹200)
    large_order = {"Paneer Roll": 2, "Cold Coffee": 2}  # ₹290 (>= ₹200)

    small_total = calculate_total(small_order, menu)
    large_total = calculate_total(large_order, menu)

    print(f"Small order payable: ₹{apply_discount(small_total)}")
    print(f"Large order payable: ₹{apply_discount(large_total)}")

    print("\nDocstring check via help(apply_discount):")
    help(apply_discount)


def main(input_func=input):
    """Main flow: show menu, take order, and print total, discount, and payable."""
    show_menu(menu)

    # Temporarily swap input if a custom feeder is passed (used for test harness)
    global input
    original_input = input
    input = input_func
    try:
        order = take_order(menu)
    finally:
        input = original_input

    if not order:
        print("\nNo items ordered")
        return

    total = calculate_total(order, menu)
    payable = apply_discount(total)
    discount = total - payable

    print("\n=== Order Summary ===")
    for item, qty in order.items():
        print(f"{item:<18} x{qty} = ₹{menu[item] * qty}")
    print(f"Total:    ₹{total}")
    print(f"Discount: ₹{discount}")
    print(f"Payable:  ₹{payable}")


def run_task4_tests():
    """Simulate the three required Task 4 scenarios."""
    print("\n--- Test A: 3 items + unknown 'Pizza' ---")
    scripted_a = iter([
        "Pizza", "Samosa", "2", "Paneer Roll", "2", "Cold Coffee", "1", "done"
    ])
    main(lambda prompt: next(scripted_a))

    print("\n--- Test B: Empty order ---")
    scripted_b = iter(["done"])
    main(lambda prompt: next(scripted_b))


if __name__ == "__main__":
    show_menu(menu)
    run_demo_checks()
    run_task4_tests()