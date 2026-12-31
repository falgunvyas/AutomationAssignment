# Session 18: Reusable BaseRegister and HostelRegister subclass


class BaseRegister:
    """Reusable registry for items keyed by room_no."""

    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def find(self, room_no):
        for item in self.items:
            if item.room_no == room_no:
                return item
        return None

    def count(self):
        return len(self.items)


class HostelRegister(BaseRegister):
    """Hostel-specific register with seat-availability lookup."""

    def first_free_room(self):
        for room in self.items:
            if len(room.occupants) < room.capacity:
                return room
        return None