# Session 18: Main entry point for hostel_allotment

from rooms import ACRoom, NonACRoom
from registers import HostelRegister


def build_hostel_register():
    """Build a HostelRegister with 3 AC rooms and 3 Non-AC rooms (total: 10 seats)."""
    register = HostelRegister()

    rooms = [
        ACRoom(101, 2, 6500, ac_charge=1500),
        ACRoom(102, 2, 7000, ac_charge=1500),
        ACRoom(103, 2, 7500, ac_charge=1500),
        NonACRoom(201, 2, 4500),
        NonACRoom(202, 1, 3500),
        NonACRoom(203, 1, 3200),
    ]

    for room in rooms:
        register.add(room)

    return register


def main():
    register = build_hostel_register()

    students = [
        "Aarav Mehta",
        "Rohan Kulkarni",
        "Vikram Nair",
        "Kabir Sharma",
        "Devansh Patel",
        "Siddharth Rao",
        "Ishaan Verma",
        "Pranav Joshi",
        "Nikhil Iyer",
        "Manav Choudhary",
    ]

    print("=== Allotting 10 Students ===")
    for student in students:
        room = register.first_free_room()
        if room is None:
            print(f"Refused {student}: Hostel is full.")
            continue
        room.allot(student)
        print(f"Allotted {student} -> Room {room.room_no}")

    # Overflow check: 11th student refused when hostel is full
    extra_student = "Harshvardhan Deshmukh"
    if register.first_free_room() is None:
        print(f"Refused {extra_student}: Hostel is full.")

    print(f"\n=== Room Summary ({register.count()} Rooms) ===")
    total_monthly_rent = 0
    for room in register.items:
        rent = room.monthly_rent()
        total_monthly_rent += rent
        occupants = ", ".join(room.occupants) if room.occupants else "Empty"
        print(f"{room} | Occupants: {occupants} | Monthly Rent: ₹{rent:,}")

    print(f"\nTotal Monthly Rent: ₹{total_monthly_rent:,}")


if __name__ == "__main__":
    main()