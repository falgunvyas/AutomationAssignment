#Tasks
#1. Write 'kirana_bill.py' that asks for the customer name, item name, quantity and price per unit using input(), stores each answer in a variable, and prints them back as one sentence with an f-string, such as: Priya bought 3 x Toor Dal at ₹142.50. Constraint: Do not do any arithmetic yet.</p>

#2. Extend 'kirana_bill.py' to convert the quantity with `int()` and the price with `float()` straight after input, then print each converted value with its `type()`, and print the quantity turned back into text with `str()` joined to the word ' units' using +. Hint: `int('3.5')` fails, so enter whole numbers for quantity. Constraint: Do not use try/except; enter only valid numbers.</p>

#3.Add a bill row to 'kirana_bill.py' using f-string format specifiers: item name left-aligned in 15 characters, quantity right-aligned in 5, and price right-aligned in 10 characters with 2 decimals. Print a header row above it with matching widths. Hint: `{item:<15}`, `{qty:>5}` and `{price:>10.2f}` are valid specifiers.</p>

#4.Finish 'kirana_bill.py' by printing a shop header that uses escape characters: the shop name inside double quotes, columns separated by `\t`, a blank line made with `\n`, and a folder path such as C:\\kirana\\bills printed with `\\`. Then run it for ('Toor Dal', 2, 142.5), ('Sugar', 5, 44) and ('Chana Dal', 1, 99.999) and paste the outputs as comments at the end.</p>

#coding

# Task 4: Shop header using escape characters (\" , \t , \n , \\)
print("\"Vadodara Kirana Mart\"\tBranch: Karelibagh\tFolder: C:\\kirana\\bills\n")

# Task 1: Collect inputs using input()
customer_name = input("Customer name: ")
item_name = input("Item name: ")
quantity_raw = input("Quantity: ")
price_raw = input("Price per unit: ")

# Task 2: Type conversion and verification (no arithmetic, no try/except)
quantity = int(quantity_raw)
price_per_unit = float(price_raw)

print("Converted quantity:", quantity, type(quantity))
print("Converted price:", price_per_unit, type(price_per_unit))
print("Quantity label: " + str(quantity) + " units")

# Task 1 (continued): Single-sentence summary with f-string (no arithmetic)
print(f"{customer_name} bought {quantity} x {item_name} at ₹{price_per_unit:.2f}.")

# Task 3: Aligned header and bill row using f-string format specifiers
print(f"{'Item':<15}{'Qty':>5}{'Price':>10}")
print(f"{item_name:<15}{quantity:>5}{price_per_unit:>10.2f}")

