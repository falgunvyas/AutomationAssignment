#Session 19 - File Handlings, JSON & Regex Essentials

#1.Write 'fest_registration.py' that asks for a student name, college, event and mobile number, and appends each registration as one line 'name,college,event,mobile' to 'registrations.txt' using `open()` in 'a' mode inside a `with` block. Register 4 fictional students, then read the file back in 'r' mode and print each line with its line number. Hint: Mode 'w' erases the file; 'a' appends.</p>

#2.Change 'fest_registration.py' to also keep registrations as a list of dictionaries saved to 'registrations.json' with `json.dump(data, file, indent=4)` and loaded with `json.load(file)` at program start, so earlier registrations survive a restart. Hint: Start with an empty list when the file is missing, using try/except FileNotFoundError. Constraint: Use `import json` only; no other packages.</p>

#3.Add validation with the `re` module to 'fest_registration.py': mobile must match `[6-9]\d{9}` and email must match `[\w.]+@\w+\.[a-z]{2,}`, both checked with `re.fullmatch()` before saving. Test with '9825012345', '1234567890', 'riya.patel@example.com' and 'riya@com'. Hint: Write patterns as raw strings, for example `r'[6-9]\d{9}'`.</p>

#4.Finish 'fest_registration.py' with a menu: 1 Register (validated, saved to JSON and appended to the text file), 2 List all, 3 Show every mobile number found in 'registrations.txt' using `re.findall()`, 4 Exit. Test with 5 registrations, one rejected for a bad mobile, and delete 'registrations.json' to check the program restarts cleanly.</p>

#Coding


import json
import re

TEXT_FILE = "registrations.txt"
JSON_FILE = "registrations.json"

MOBILE_PATTERN = re.compile(r"[6-9]\d{9}")
EMAIL_PATTERN = re.compile(r"[\w.]+@\w+\.[a-z]{2,}")


def is_valid_mobile(mobile):
    """Return True if mobile is a 10-digit Indian number starting with 6-9."""
    return MOBILE_PATTERN.fullmatch(mobile.strip()) is not None


def is_valid_email(email):
    """Return True if email matches the required regex pattern."""
    return EMAIL_PATTERN.fullmatch(email.strip()) is not None


def load_registrations():
    """Load registrations from JSON; return an empty list if file is missing."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []


def save_registrations_json(records):
    """Persist registrations list of dicts to JSON with indentation."""
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)


def append_registration_text(record):
    """Append one CSV-style record line to registrations.txt."""
    line = (
        f"{record['name']},{record['college']},{record['event']},"
        f"{record['mobile']},{record['email']}\n"
    )
    with open(TEXT_FILE, "a", encoding="utf-8") as file:
        file.write(line)


def print_text_file_with_lines():
    """Read registrations.txt and print each line with its line number."""
    print(f"\n=== {TEXT_FILE} (Line-numbered) ===")
    try:
        with open(TEXT_FILE, "r", encoding="utf-8") as file:
            for line_no, line in enumerate(file, start=1):
                print(f"{line_no}: {line.rstrip()}")
    except FileNotFoundError:
        print("No text file found yet.")


def register_student(records, name=None, college=None, event=None, mobile=None, email=None):
    """Validate and register a student into both JSON and TXT storage."""
    if name is None:
        name = input("Student name: ").strip()
    if college is None:
        college = input("College: ").strip()
    if event is None:
        event = input("Event: ").strip()
    if mobile is None:
        mobile = input("Mobile (10 digits, starts 6-9): ").strip()
    if email is None:
        email = input("Email: ").strip()

    if not is_valid_mobile(mobile):
        print(f"Rejected registration for '{name}': invalid mobile '{mobile}'.")
        return False

    if not is_valid_email(email):
        print(f"Rejected registration for '{name}': invalid email '{email}'.")
        return False

    record = {
        "name": name,
        "college": college,
        "event": event,
        "mobile": mobile,
        "email": email,
    }
    records.append(record)
    save_registrations_json(records)
    append_registration_text(record)
    print(f"Registered {name} for {event}.")
    return True


def list_registrations(records):
    """Print all registrations loaded from memory/JSON."""
    print("\n=== All Registrations ===")
    if not records:
        print("No registrations found.")
        return

    for idx, rec in enumerate(records, start=1):
        print(
            f"{idx}. {rec['name']} | {rec['college']} | {rec['event']} | "
            f"{rec['mobile']} | {rec['email']}"
        )


def extract_mobiles_from_text():
    """Find and display every mobile number in registrations.txt using re.findall()."""
    print(f"\n=== Mobiles Found in {TEXT_FILE} ===")
    try:
        with open(TEXT_FILE, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"{TEXT_FILE} does not exist yet.")
        return []

    mobiles = re.findall(r"[6-9]\d{9}", content)
    print("Extracted mobiles:", mobiles)
    return mobiles


def menu_loop():
    """Interactive menu loop for fest registration."""
    records = load_registrations()

    while True:
        print("\n1. Register")
        print("2. List all")
        print("3. Show every mobile number found in registrations.txt")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            register_student(records)
        elif choice == "2":
            list_registrations(records)
        elif choice == "3":
            extract_mobiles_from_text()
        elif choice == "4":
            print("Exiting fest registration.")
            break
        else:
            print("Invalid choice. Enter 1 to 4.")


def run_regex_tests():
    """Run Task 3 sample regex checks."""
    print("=== Task 3: Regex Validation Tests ===")
    for value in ("9825012345", "1234567890"):
        print(f"Mobile {value!r} -> {is_valid_mobile(value)}")
    for value in ("riya.patel@example.com", "riya@com"):
        print(f"Email  {value!r} -> {is_valid_email(value)}")


def run_sample_batch():
    """Simulate 5 registrations (1 rejected for bad mobile) + file inspection."""
    records = load_registrations()

    sample_entries = [
        ("Aarav Mehta", "NTC Vadodara", "Code Sprint", "9825012345", "aarav.mehta@example.com"),
        ("Riya Patel", "Parul University", "UI Hackathon", "9876543210", "riya.patel@example.com"),
        ("Kabir Nair", "MSU Baroda", "Robo Race", "1234567890", "kabir.nair@example.com"),  # Rejected
        ("Meera Joshi", "SVNIT", "Data Quest", "9123456789", "meera.joshi@example.com"),
        ("Devansh Rao", "NTC Vadodara", "Quiz Bowl", "8899776655", "devansh.rao@example.com"),
    ]

    print("\n=== Task 4 Batch Test (5 entries, 1 rejected) ===")
    for entry in sample_entries:
        register_student(records, *entry)

    list_registrations(records)
    print_text_file_with_lines()
    extract_mobiles_from_text()


if __name__ == "__main__":
    run_regex_tests()
    run_sample_batch()
    # Uncomment for interactive CLI menu:
    # menu_loop()