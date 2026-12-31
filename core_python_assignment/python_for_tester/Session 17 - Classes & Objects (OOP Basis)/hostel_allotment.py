# Session 17: Classes & Objects (OOP Basics) Tasks

#1.Create 'hostel_allotment.py' with a class `Room` whose `__init__(self, room_no, capacity, rent)` sets those three attributes and an empty `occupants` list, plus a method `describe()` that prints the room details. Create 5 Room objects for a fictional PG (capacities 1 to 4, rents ₹3,000 to ₹9,000) and call `describe()` on each. Hint: Create objects with `Room(101, 2, 5500)`; self is passed automatically.</p>

#2.Add methods `allot(student_name)` and `vacate(student_name)` to `Room` in 'hostel_allotment.py'. `allot` returns True and stores the name when a seat is free and False when the room is full; `vacate` returns True only if the student was there. Test by filling a 2-seat room with 3 students and vacating a name that is not present. Hint: Compare `len(self.occupants)` with `self.capacity`.</p>

#3.Add a class attribute `pg_name` (your fictional PG's name) and a `__str__` method to `Room` so that `print(room)` shows a line like 'Sunrise PG - Room 101: 1/2 occupied, ₹5,500'. Print all 5 rooms using print(room). Hint: Define `pg_name` inside the class but outside any method; `__str__` must return a string, not print it.</p>

#4.Finish 'hostel_allotment.py' with a menu loop: allot a student to the first room with a free seat, vacate a student by name from any room, show all rooms, exit. Test with total capacity of 8 seats and 9 students (the 9th is refused), then vacate one student and allot the 9th again. Paste the final room list as a comment.</p>

#coding

class Room:
    """Represents a PG room with allotment and vacating helpers."""

    pg_name = "Sunrise PG"

    def __init__(self, room_no, capacity, rent):
        self.room_no = room_no
        self.capacity = capacity
        self.rent = rent
        self.occupants = []

    def describe(self):
        """Print room details."""
        occupants_text = ", ".join(self.occupants) if self.occupants else "Empty"
        print(
            f"Room {self.room_no} | Capacity: {self.capacity} | "
            f"Rent: ₹{self.rent:,} | Occupants: {occupants_text}"
        )

    def allot(self, student_name):
        """Allot a seat if free; return True on success, False if full."""
        if len(self.occupants) >= self.capacity:
            return False
        self.occupants.append(student_name)
        return True

    def vacate(self, student_name):
        """Remove student if present; return True on success, False otherwise."""
        if student_name not in self.occupants:
            return False
        self.occupants.remove(student_name)
        return True

    def __str__(self):
        return (
            f"{self.pg_name} - Room {self.room_no}: "
            f"{len(self.occupants)}/{self.capacity} occupied, ₹{self.rent:,}"
        )


def create_rooms():
    """Create 5 PG rooms with total capacity 8 (capacities 1 to 4, rents ₹3,000 to ₹9,000)."""
    return [
        Room(101, 1, 9000),
        Room(102, 2, 6500),
        Room(103, 2, 5500),
        Room(104, 1, 7500),
        Room(105, 2, 3000),
    ]


def allot_to_first_free_room(rooms, student_name):
    """Allot a student to the first room with a free seat."""
    for room in rooms:
        if room.allot(student_name):
            print(f"Allotted {student_name} to Room {room.room_no}.")
            return True
    print(f"No free seat available for {student_name} (all rooms full).")
    return False


def vacate_from_any_room(rooms, student_name):
    """Vacate a student by name from whichever room holds them."""
    for room in rooms:
        if room.vacate(student_name):
            print(f"Vacated {student_name} from Room {room.room_no}.")
            return True
    print(f"{student_name} was not found in any room.")
    return False


def show_all_rooms(rooms):
    """Print all rooms using Room.__str__."""
    print(f"\n=== {Room.pg_name} Room Status ===")
    for room in rooms:
        print(room)


def menu_loop(rooms):
    """Interactive menu loop for hostel room allotment."""
    while True:
        print("\n1. Allot student")
        print("2. Vacate student")
        print("3. Show all rooms")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if name:
                allot_to_first_free_room(rooms, name)
        elif choice == "2":
            name = input("Enter student name to vacate: ").strip()
            if name:
                vacate_from_any_room(rooms, name)
        elif choice == "3":
            show_all_rooms(rooms)
        elif choice == "4":
            print("Exiting hostel allotment.")
            break
        else:
            print("Invalid option. Please choose 1 to 4.")


def run_tests():
    # Task 1: describe() on 5 rooms
    rooms = create_rooms()
    print("=== Task 1: Room Descriptions ===")
    for room in rooms:
        room.describe()

    # Task 2: 2-seat room with 3 students + vacating absent student
    print("\n=== Task 2: Single-Room Allot & Vacate Checks ===")
    test_room = Room(201, 2, 5500)
    print("Allot Riya:", test_room.allot("Riya"))
    print("Allot Neha:", test_room.allot("Neha"))
    print("Allot Pooja (full):", test_room.allot("Pooja"))
    print("Vacate Kabir (not present):", test_room.vacate("Kabir"))

    # Task 3: print(room) via __str__ and pg_name
    print("\n=== Task 3: __str__ Output ===")
    for room in rooms:
        print(room)

    # Task 4: Total capacity 8, allot 9 students (9th refused), vacate 1, allot 9th again
    print("\n=== Task 4: 8-Seat Capacity & 9-Student Test ===")
    students = [
        "Aarav",
        "Rohan",
        "Vikram",
        "Kabir",
        "Devansh",
        "Siddharth",
        "Ishaan",
        "Pranav",
        "Nikhil",
    ]
    for student in students:
        allot_to_first_free_room(rooms, student)

    vacate_from_any_room(rooms, "Kabir")
    allot_to_first_free_room(rooms, "Nikhil")

    show_all_rooms(rooms)


if __name__ == "__main__":
    run_tests()
    # Uncomment to run interactive menu:
    # menu_loop(create_rooms())

