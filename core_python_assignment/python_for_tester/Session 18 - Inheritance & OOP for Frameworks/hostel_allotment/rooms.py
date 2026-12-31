#Session 18 - Inheritance & OOP for Frameworks

#1.Create 'rooms.py' with your `Room` class from 'hostel_allotment.py' and add subclasses `ACRoom(Room)` and `NonACRoom(Room)`; `ACRoom` takes an extra `ac_charge` and sets it with `super().__init__(...)`. Make one object of each and print them. Hint: Call `super().__init__(room_no, capacity, rent)` without passing self. If you missed the last session, a Room with room_no, capacity and rent is enough.</p>

#2.Add a method `monthly_rent()` in 'rooms.py': `Room` returns the rent, `ACRoom` overrides it to return rent plus `ac_charge` (₹1,500), and `NonACRoom` overrides it to return rent plus ₹300 maintenance. Put 6 mixed rooms in a list and print each monthly rent in one loop without checking the room type. Hint: The same call, `room.monthly_rent()`, runs different code per class.</p>


#3.Create 'registers.py' with a reusable `BaseRegister` class that holds an `items` list and has `add(item)`, `find(room_no)` and `count()` methods, then a subclass `HostelRegister(BaseRegister)` that adds `first_free_room()`. Use it with 3 ACRoom and 3 NonACRoom objects. Hint: Put behaviour every register needs in the base class, and hostel-only behaviour in the subclass.</p>

#4.Finish with 'hostel_main.py' that imports 'rooms.py' and 'registers.py', builds a `HostelRegister` of 6 rooms (3 AC, 3 non-AC), allots 10 fictional students using `first_free_room()`, and prints each room with its monthly rent and the total monthly rent. Test with a full hostel (extra student refused). Submit the folder 'hostel_allotment'.</p>

#coding

# Session 18: Room hierarchy with inheritance and polymorphism


class Room:
    """Base PG room class."""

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
            f"Base Rent: ₹{self.rent:,} | Occupants: {occupants_text}"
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

    def monthly_rent(self):
        """Return base monthly rent."""
        return self.rent

    def __str__(self):
        return (
            f"{self.pg_name} - Room {self.room_no}: "
            f"{len(self.occupants)}/{self.capacity} occupied, ₹{self.monthly_rent():,}/mo"
        )


class ACRoom(Room):
    """Air-conditioned room subclass."""

    def __init__(self, room_no, capacity, rent, ac_charge=1500):
        super().__init__(room_no, capacity, rent)
        self.ac_charge = ac_charge

    def monthly_rent(self):
        return self.rent + self.ac_charge

    def __str__(self):
        return (
            f"{self.pg_name} - AC Room {self.room_no}: "
            f"{len(self.occupants)}/{self.capacity} occupied, ₹{self.monthly_rent():,}/mo"
        )


class NonACRoom(Room):
    """Non-AC room subclass with fixed monthly maintenance charge."""

    maintenance_charge = 300

    def monthly_rent(self):
        return self.rent + self.maintenance_charge

    def __str__(self):
        return (
            f"{self.pg_name} - Non-AC Room {self.room_no}: "
            f"{len(self.occupants)}/{self.capacity} occupied, ₹{self.monthly_rent():,}/mo"
        )


if __name__ == "__main__":
    # Task 1: One object of each subclass
    ac_sample = ACRoom(101, 2, 6500, ac_charge=1500)
    non_ac_sample = NonACRoom(201, 2, 4500)
    print("=== Task 1: Sample Subclass Objects ===")
    print(ac_sample)
    print(non_ac_sample)

    # Task 2: Polymorphic monthly_rent() across 6 mixed rooms
    mixed_rooms = [
        ACRoom(101, 2, 6500, 1500),
        ACRoom(102, 2, 7000, 1500),
        ACRoom(103, 1, 8500, 1500),
        NonACRoom(201, 2, 4500),
        NonACRoom(202, 2, 4000),
        NonACRoom(203, 1, 3500),
    ]
    print("\n=== Task 2: Monthly Rents (Polymorphic) ===")
    for room in mixed_rooms:
        print(f"Room {room.room_no}: ₹{room.monthly_rent():,}")