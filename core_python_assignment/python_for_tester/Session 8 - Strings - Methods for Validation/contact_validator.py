#Session 8 - Strings  - Methods for Validation
#1. Write 'contact_validator.py' that reads a raw mobile number with input(), cleans it using `strip()`, `replace()` and `startswith()` (remove spaces, hyphens and a leading '+91'), and prints 'Valid mobile' only when what is left has exactly 10 characters, passes `isdigit()` and starts with 6, 7, 8 or 9. Hint: `replace()` returns a new string; the original text does not change.</p>

#2.Add a PIN code check to 'contact_validator.py': after `strip()`, the PIN must pass `isdigit()`, have length 6 and not start with '0'. Print a separate error message for every rule that fails, so an entry like ' 0123 ' shows two errors. Constraint: Check each rule with its own if statement, not if/elif.</p>

#3.Add a name check to 'contact_validator.py': after `strip()`, a full name must contain exactly one space (use `count()`), and the rest must be letters only (remove the space with `replace()` and test with `isalpha()`). Print the name in title case with `title()`. Test with 'riya PATEL', 'Karan', 'Dev2 Shah'.</p>

#4.Finish 'contact_validator.py' with a while loop that keeps reading mobile numbers until the user types 'done' in any capitalisation (use `lower()`), prints VALID or INVALID for each one, and finally prints the counts. Test with '+91 98250-12345', '12345', '98250 1234x', '5987654321', ' 9825012345 ' and 'DONE', and paste outputs as comments.</p>

def validate_mobile(raw_mobile: str) -> bool:
    """Clean and validate an Indian 10-digit mobile number."""
    cleaned = raw_mobile.strip()

    # Remove optional leading '+91' (with or without following space/hyphen)
    if cleaned.startswith("+91"):
        cleaned = cleaned[3:].lstrip(" -")

    # Remove spaces and hyphens (replace() returns a new string)
    cleaned = cleaned.replace(" ", "").replace("-", "")

    if (
        len(cleaned) == 10
        and cleaned.isdigit()
        and cleaned[0] in ("6", "7", "8", "9")
    ):
        print("Valid mobile")
        return True

    print("Invalid mobile")
    return False


def validate_pin(raw_pin: str) -> bool:
    """Validate PIN using separate if statements so every failure prints."""
    pin = raw_pin.strip()
    is_valid = True

    if not pin.isdigit():
        print("PIN error: must contain digits only.")
        is_valid = False

    if len(pin) != 6:
        print("PIN error: must be exactly 6 characters long.")
        is_valid = False

    if pin.startswith("0"):
        print("PIN error: must not start with '0'.")
        is_valid = False

    if is_valid:
        print(f"Valid PIN: {pin}")
    return is_valid


def validate_name(raw_name: str) -> bool:
    """Validate full name with exactly one space and alphabetic characters."""
    name = raw_name.strip()
    letters_only = name.replace(" ", "", 1)

    if name.count(" ") == 1 and letters_only.isalpha():
        print(f"Valid name: {name.title()}")
        return True

    print(f"Invalid name: {name}")
    return False


# Task 1: Single mobile check
single_mobile = input("Enter mobile number to validate: ")
validate_mobile(single_mobile)

# Task 2: PIN code check
pin_input = input("Enter PIN code: ")
validate_pin(pin_input)

# Task 3: Full name check (also handles the required sample checks if run directly)
name_input = input("Enter full name: ")
validate_name(name_input)

print("\nSample name checks:")
for sample_name in ("riya PATEL", "Karan", "Dev2 Shah"):
    validate_name(sample_name)

# Task 4: Loop mobile validation until 'done' (case-insensitive)
valid_count = 0
invalid_count = 0

print("\nEnter mobile numbers (type 'done' to finish):")
while True:
    entry = input("Mobile: ")
    if entry.strip().lower() == "done":
        break

    if validate_mobile(entry):
        print("VALID")
        valid_count += 1
    else:
        print("INVALID")
        invalid_count += 1

print(f"\nSummary -> VALID: {valid_count}, INVALID: {invalid_count}")

