#Session 13 -  Functions Arguments & Lambda

#1.Update 'canteen_orders.py' so `calculate_total(order, menu, gst_percent=5, packing_charge=0)` uses default arguments and returns the total with GST and packing. Call it three ways: positional only, with `gst_percent=0`, and with `packing_charge=10`, using keyword arguments, and print all three results. Hint: Parameters with default values must come after those without. Constraint: Do not import any module.</p>

#2.Write `print_bill(customer, *items, **charges)` in 'canteen_orders.py' that prints the customer name, one line per item, and one line per extra charge such as `packing=10, delivery=20`. Call it with 3 items and 2 charges. Hint: `*items` gathers extra positional arguments into a tuple and `**charges` gathers keyword arguments into a dictionary.</p>

#3.Sort the canteen menu in 'canteen_orders.py' by price using `sorted()` with a lambda as the key, cheapest first, and print the five cheapest items; also print the dearest item using `max()` with a lambda key. Hint: `sorted(menu.items(), key=lambda pair: pair[1])` sorts (name, price) pairs by price.</p>

#4.Finish 'canteen_orders.py' with a Student Specials board built using `filter()` and `map()` with lambdas: keep items priced ₹40 or below, then show each with a 20% student discount rounded to 2 decimals. Test with your 8-item menu and with a menu where no item qualifies, printing 'No specials today'. Hint: `filter()` and `map()` return iterators, so wrap them in `list()` to print.</p>

#Coding

# Session 12 & 13: Canteen Orders (no imports, no classes)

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


# Session 13, Task 1: Default arguments for GST and packing charge
def calculate_total(order, menu_items, gst_percent=5, packing_charge=0):
    """Return subtotal plus GST and packing charge; skip unknown items."""
    subtotal = 0
    for item, quantity in order.items():
        price = menu_items.get(item)
        if price is None:
            continue
        subtotal += price * quantity

    gst_amount = subtotal * (gst_percent / 100)
    return round(subtotal + gst_amount + packing_charge, 2)


def apply_discount(total):
    """Return total minus ₹15 when total is at least ₹200, else unchanged."""
    if total >= 200:
        return total - 15
    return total


# Session 13, Task 2: *args and **kwargs bill printer
def print_bill(customer, *items, **charges):
    """Print customer bill with variable positional items and keyword charges."""
    print(f"\n=== Bill for {customer} ===")
    print("Items:")
    for item in items:
        print(f"  - {item}")

    if charges:
        print("Extra Charges:")
        for label, amount in charges.items():
            print(f"  - {label}: ₹{amount}")


# Session 13, Task 3: Lambda keys with sorted() and max()
def show_price_highlights(menu_items):
    """Print 5 cheapest items and the dearest item using lambda keys."""
    cheapest_five = sorted(menu_items.items(), key=lambda pair: pair[1])[:5]
    dearest_item, dearest_price = max(menu_items.items(), key=lambda pair: pair[1])

    print("\n=== 5 Cheapest Items ===")
    for item, price in cheapest_five:
        print(f"{item:<18} ₹{price}")

    print(f"\nDearest Item: {dearest_item} (₹{dearest_price})")


# Session 13, Task 4: Student Specials board with filter(), map(), and lambdas
def show_student_specials(menu_items, board_label="Menu"):
    """Show items priced <= ₹40 with a 20% student discount (rounded to 2 dp)."""
    eligible = list(filter(lambda pair: pair[1] <= 40, menu_items.items()))

    print(f"\n=== Student Specials ({board_label}) ===")
    if not eligible:
        print("No specials today")
        return

    discounted = list(
        map(
            lambda pair: (pair[0], pair[1], round(pair[1] * 0.80, 2)),
            eligible,
        )
    )
    for item, original_price, student_price in discounted:
        print(f"{item:<18} Original: ₹{original_price:>2} -> Student: ₹{student_price:.2f}")


def main():
    show_menu(menu)

    # Task 1 calls: positional only, gst_percent=0, packing_charge=10
    sample_order = {"Samosa": 3, "Masala Dosa": 1, "Burger": 1}  # subtotal = 135
    total_positional = calculate_total(sample_order, menu)
    total_no_gst = calculate_total(sample_order, menu, gst_percent=0)
    total_with_packing = calculate_total(sample_order, menu, packing_charge=10)

    print("\n=== Task 1: calculate_total() Calls ===")
    print("Positional only (5% GST, ₹0 packing):", total_positional)
    print("Keyword gst_percent=0:              ", total_no_gst)
    print("Keyword packing_charge=10:          ", total_with_packing)

    # Task 2 call: 3 items and 2 charges
    print_bill(
        "Falgun",
        "Samosa x2",
        "Masala Dosa x1",
        "Cold Coffee x1",
        packing=10,
        delivery=20,
    )

    # Task 3 call: sorted() and max() with lambdas
    show_price_highlights(menu)

    # Task 4 calls: 8-item menu and empty-qualifying menu
    show_student_specials(menu, "8-item menu")

    premium_only_menu = {
        "Paneer Club Sandwich": 95,
        "Tandoori Wrap": 110,
        "Cold Brew Latte": 120,
    }
    show_student_specials(premium_only_menu, "Premium-only menu")


if __name__ == "__main__":
    main()