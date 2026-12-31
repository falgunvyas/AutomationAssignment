#Tasks
#1.Write 'contact_parser.py' with a fictional phone number stored as the text '+91 98250 12345' and use slicing to print the country code, the first five digits and the last five digits on separate lines. Hint: Slices are `text[start:stop]`; the stop position is not included, and the space after +91 sits at index 3.</p>

#2.Extend 'contact_parser.py' to mask three fictional phone numbers of the same format so only the last 4 digits show, for example 'XXXXXXXX2345'. Build each masked value with negative-index slicing, concatenation and `len()`, and also print each number reversed using `[::-1]`. Hint: `phone[-4:]` gives the last four characters.</p>

#3.Fix a mistyped PIN code in 'contact_parser.py': the text '38O015' has the letter O at index 2 instead of the digit 0. Build the corrected PIN from slices and concatenation, then print both versions and the length of the PIN. Hint: Strings are immutable, so `pin[2] = '0'` fails; join `pin[:2]`, '0' and `pin[3:]`. Constraint: Do not use replace().</p>

#4.Finish 'contact_parser.py' by reading an address tag such as 'AMD-380015-GJ' with input() and printing the city code, the PIN and the state code using slices. If `len(tag)` is not 13, print 'Bad tag length' instead. Test with 'AMD-380015-GJ', 'SRT-395003-GJ' and 'RJK-3600-GJ' and paste the three outputs as comments.</p>

#coding

# Task 1: Slice country code, first five digits, and last five digits
phone = "+91 98250 12345"
country_code = phone[0:3]
first_five = phone[4:9]
last_five = phone[10:15]

print("Country code:", country_code)
print("First five digits:", first_five)
print("Last five digits:", last_five)

# Task 2: Mask three phone numbers (only last 4 digits visible) and reverse each
phones = [
    "+91 98250 12345",
    "+91 94260 67890",
    "+91 99090 54321",
]

print("\nMasked & Reversed Numbers:")
for number in phones:
    last_four = number[-4:]
    mask_length = len(number) - len(last_four)
    masked = ("X" * mask_length) + last_four
    reversed_number = number[::-1]
    print(f"Original: {number} | Masked: {masked} | Reversed: {reversed_number}")

# Task 3: Fix mistyped PIN code using slicing & concatenation (no replace())
bad_pin = "38O015"
fixed_pin = bad_pin[:2] + "0" + bad_pin[3:]

print("\nPIN check:")
print("Original PIN:", bad_pin, "| Length:", len(bad_pin))
print("Fixed PIN:   ", fixed_pin, "| Length:", len(fixed_pin))

# Task 4: Parse and validate address tag (expected format: AMD-380015-GJ, length 13)
tag = input("\nEnter address tag: ")

if len(tag) != 13:
    print("Bad tag length")
else:
    city_code = tag[0:3]
    pin_code = tag[4:10]
    state_code = tag[11:13]
    print("City code:", city_code)
    print("PIN:", pin_code)
    print("State code:", state_code)


