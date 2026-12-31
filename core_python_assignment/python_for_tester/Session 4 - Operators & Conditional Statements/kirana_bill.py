#1.Replace the fixed rate in 'kirana_bill.py' by asking for a category code: G for grocery (5% GST), S for snacks (12%) and H for household (18%). Choose the rate with if/elif/else, and for any other code print 'Invalid category' and no bill. Hint: Compare text with `==`, not `=`. Constraint: Enter codes in capital letters.</p>

#2.Add discount rules to 'kirana_bill.py' using comparison and logical operators: 5% off the amount when it is at least ₹1,000 and the customer is a member (Y/N), plus ₹10 off when the quantity is an exact multiple of 12. Print the discount line only when a discount applies. Hint: `quantity % 12 == 0` is True for 12, 24 and 36.</p>

#3.Finish 'kirana_bill.py' with a nested if for delivery: ask whether home delivery is wanted (Y/N); add ₹20 only when the final bill is below ₹500, otherwise print 'Free delivery'. Test with (G, 12 units at ₹100, member Y, delivery Y), (S, 3 at ₹40, N, Y), (H, 1 at ₹250, N, N) and category X, and paste all four outputs as comments.</p>

#4.Extend 'kirana_bill.py' to calculate the line amount as quantity times price and the GST amount as 5% of it using `*` and `/`, then print amount, GST and total rounded to 2 decimals. Hint: `round(value, 2)` rounds to 2 places. Constraint: Use the fixed 5% rate for now. If you missed the last session, build a small version that reads item, quantity and price first.</p>

item_name = input("Item name: ")
quantity = int(input("Quantity: "))
price_per_unit = float(input("Price per unit: "))
category = input("Category code (G/S/H): ")

# Task 1: Choose GST rate using if / elif / else
if category == "G":
    gst_rate = 0.05
elif category == "S":
    gst_rate = 0.12
elif category == "H":
    gst_rate = 0.18
else:
    print("Invalid category")
    raise SystemExit

is_member = input("Member (Y/N): ")
wants_delivery = input("Home delivery (Y/N): ")

# Task 4: Line amount calculation (* and /)
amount = quantity * price_per_unit

# Task 2: Discount rules using comparison, modulo, and logical operators
discount = 0.0
member_discount = 0.0
dozen_discount = 0.0

if amount >= 1000 and is_member == "Y":
    member_discount = amount * 0.05
    discount += member_discount

if quantity % 12 == 0:
    dozen_discount = 10.0
    discount += dozen_discount

discounted_amount = amount - discount
if discounted_amount < 0:
    discounted_amount = 0.0

# GST on discounted taxable amount (or swap to `amount` if your instructor wants pre-discount GST)
gst_amount = (discounted_amount * (gst_rate * 100)) / 100
final_bill = discounted_amount + gst_amount

# Task 3: Nested if for home delivery
delivery_fee = 0.0
delivery_status = "No delivery"

if wants_delivery == "Y":
    if final_bill < 500:
        delivery_fee = 20.0
        final_bill += delivery_fee
        delivery_status = "Delivery fee: ₹20.00"
    else:
        delivery_status = "Free delivery"

# Print bill summary
print(f"Item: {item_name}")
print(f"Amount: {round(amount, 2)}")
if member_discount > 0:
    print(f"Member discount (5%): -{round(member_discount, 2)}")
if dozen_discount > 0:
    print(f"Dozen discount: -{round(dozen_discount, 2)}")
print(f"GST ({int(gst_rate * 100)}%): {round(gst_amount, 2)}")
if wants_delivery == "Y":
    print(delivery_status)
print(f"Total: {round(final_bill, 2)}")

