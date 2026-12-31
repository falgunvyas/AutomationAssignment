def create_slots(total=10):
    """Create a dictionary mapping slot numbers 1..total to None (free)."""
    return {slot_no: None for slot_no in range(1, total + 1)}


def allot_slot(slots, vehicle_no):
    """Assign the first free slot to vehicle_no and return the slot number, or None if full."""
    for slot_no, occupant in slots.items():
        if occupant is None:
            slots[slot_no] = vehicle_no
            return slot_no
    return None


def release_slot(slots, vehicle_no):
    """Free the slot occupied by vehicle_no and return its slot number, or None if not found."""
    for slot_no, occupant in slots.items():
        if occupant == vehicle_no:
            slots[slot_no] = None
            return slot_no
    return None