#Session 11 - Dictonaries (inclu - Nestes / JSON - style)

#1.Create 'library_register.py' with a nested dictionary `books` keyed by book ID ('B101' to 'B106'). Each value is a dictionary with 'title', 'author', 'copies' (int, 1 to 4) and 'issued_to' (an empty list). Use fictional titles and authors, and print every book with a for loop over `books.items()`. Hint: Use `for book_id, details in books.items():` and `details['title']`.</p>

#2.Add an issue step to 'library_register.py': ask for a book ID and a member name, use `.get()` to detect unknown IDs, refuse when copies is 0, otherwise decrease 'copies' by 1 and append the member to that book's 'issued_to' list. Hint: `books.get(book_id)` returns None for a missing key, but `books[book_id]` stops the program. Constraint: Do not use try/except.</p>

#3.Add a return step to 'library_register.py': ask for a book ID and member name, check with `in` that the member is in 'issued_to', then remove the member and increase 'copies' by 1. If the member never issued that book, print 'This member has not issued this book'. Hint: `list.remove(value)` deletes the first match.</p>

#4.Finish 'library_register.py' with a menu loop: 1 Issue, 2 Return, 3 Add new book (refuse an existing ID using `in`), 4 Show register, 5 Exit. Test this sequence: issue B101 to 'Meera' until copies run out, return B101 by 'Meera', add 'B107', issue 'B999' (unknown). Paste the final register output as a comment at the end.</p>

#Coding


# Task 1: Nested dictionary keyed by book ID ('B101' to 'B106')
books = {
    "B101": {
        "title": "Echoes of Glass",
        "author": "Nandini Kulkarni",
        "copies": 3,
        "issued_to": [],
    },
    "B102": {
        "title": "The Clockwork Harbor",
        "author": "Rohan Deshmukh",
        "copies": 2,
        "issued_to": [],
    },
    "B103": {
        "title": "Monsoon Atlas",
        "author": "Meenakshi Iyer",
        "copies": 4,
        "issued_to": [],
    },
    "B104": {
        "title": "Letters from Cedar Ridge",
        "author": "Siddharth Verma",
        "copies": 1,
        "issued_to": [],
    },
    "B105": {
        "title": "Signals in the Fog",
        "author": "Ananya Chatterjee",
        "copies": 2,
        "issued_to": [],
    },
    "B106": {
        "title": "Ironwood Chronicle",
        "author": "Vikramaditya Rao",
        "copies": 3,
        "issued_to": [],
    },
}


def print_register(register):
    print("\n=== Library Register ===")
    for book_id, details in register.items():
        issued_list = ", ".join(details["issued_to"]) if details["issued_to"] else "None"
        print(
            f"{book_id} | {details['title']} by {details['author']} | "
            f"Copies: {details['copies']} | Issued to: {issued_list}"
        )


# Initial register printout (Task 1)
print_register(books)


# Task 2: Issue a book using .get() (no try/except)
def issue_book(register, book_id=None, member_name=None):
    if book_id is None:
        book_id = input("Enter book ID to issue: ").strip().upper()
    if member_name is None:
        member_name = input("Enter member name: ").strip()

    details = register.get(book_id)
    if details is None:
        print(f"Unknown book ID: {book_id}")
        return

    if details["copies"] <= 0:
        print(f"Cannot issue {book_id} ({details['title']}): 0 copies available.")
        return

    details["copies"] -= 1
    details["issued_to"].append(member_name)
    print(f"Issued {book_id} to {member_name}. Remaining copies: {details['copies']}")


# Task 3: Return a book using 'in' and list.remove()
def return_book(register, book_id=None, member_name=None):
    if book_id is None:
        book_id = input("Enter book ID to return: ").strip().upper()
    if member_name is None:
        member_name = input("Enter member name: ").strip()

    details = register.get(book_id)
    if details is None:
        print(f"Unknown book ID: {book_id}")
        return

    if member_name not in details["issued_to"]:
        print("This member has not issued this book")
        return

    details["issued_to"].remove(member_name)
    details["copies"] += 1
    print(f"Returned {book_id} from {member_name}. Available copies: {details['copies']}")


# Task 4 helper: Add new book (refuse existing ID using 'in')
def add_book(register, book_id=None, title=None, author=None, copies=None):
    if book_id is None:
        book_id = input("Enter new book ID: ").strip().upper()
    if book_id in register:
        print(f"Book ID {book_id} already exists. Refusing to add.")
        return

    if title is None:
        title = input("Enter title: ").strip()
    if author is None:
        author = input("Enter author: ").strip()
    if copies is None:
        raw_copies = input("Enter number of copies (1-4): ").strip()
        if not raw_copies.isdigit():
            print("Invalid copies count. Must be a whole number.")
            return
        copies = int(raw_copies)

    register[book_id] = {
        "title": title,
        "author": author,
        "copies": copies,
        "issued_to": [],
    }
    print(f"Added {book_id} ({title}) with {copies} copies.")


def menu_loop(register):
    while True:
        print("\n1. Issue")
        print("2. Return")
        print("3. Add new book")
        print("4. Show register")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            issue_book(register)
        elif choice == "2":
            return_book(register)
        elif choice == "3":
            add_book(register)
        elif choice == "4":
            print_register(register)
        elif choice == "5":
            print("Exiting library register.")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


def run_test_sequence():
    # Issue B101 to 'Meera' until copies run out (B101 starts with 3 copies)
    issue_book(books, "B101", "Meera")
    issue_book(books, "B101", "Meera")
    issue_book(books, "B101", "Meera")
    issue_book(books, "B101", "Meera")  # Refused: 0 copies left

    # Return B101 by 'Meera'
    return_book(books, "B101", "Meera")

    # Add 'B107'
    add_book(books, "B107", "Glass Lanterns", "Devika Joshi", 2)

    # Issue 'B999' (unknown)
    issue_book(books, "B999", "Meera")

    # Final register output
    print_register(books)


if __name__ == "__main__":
    run_test_sequence()
    # Uncomment the line below to run the interactive menu instead:
    # menu_loop(books)


