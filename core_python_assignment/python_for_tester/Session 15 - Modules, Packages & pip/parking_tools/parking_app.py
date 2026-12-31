from parking_tools.fees import calculate_fee, hours_from_minutes
from parking_tools import slots as slot_ops


def main():
    # Task 1: Fee schedule for 1, 3, and 30 hours (two-wheeler & four-wheeler)
    print("=== Hourly Fee Schedule ===")
    for hours in (1, 3, 30):
        two_w = calculate_fee("two-wheeler", hours)
        four_w = calculate_fee("four-wheeler", hours)
        print(f"{hours:2d}h -> Two-wheeler: ₹{two_w} | Four-wheeler: ₹{four_w}")

    # Task 2: Slot allotment (3 vehicles) and release (1 vehicle)
    slots = slot_ops.create_slots(10)
    print("\n=== Slot Operations ===")
    s1 = slot_ops.allot_slot(slots, "GJ06AB1111")
    s2 = slot_ops.allot_slot(slots, "GJ06CD2222")
    s3 = slot_ops.allot_slot(slots, "GJ06EF3333")
    print(f"Allotted slots: GJ06AB1111->#{s1}, GJ06CD2222->#{s2}, GJ06EF3333->#{s3}")

    released = slot_ops.release_slot(slots, "GJ06CD2222")
    print(f"Released GJ06CD2222 from slot #{released}")
    occupied = {k: v for k, v in slots.items() if v is not None}
    print("Currently occupied:", occupied)

    # Task 3: Interactive minutes-based fee lookup
    print("\n=== Minutes-Based Fee Lookup ===")
    raw_minutes = input("Enter minutes parked (for four-wheeler): ").strip()
    if raw_minutes.isdigit():
        minutes = int(raw_minutes)
        billed_hours = hours_from_minutes(minutes)
        fee = calculate_fee("four-wheeler", billed_hours)
        print(f"{minutes} min -> {billed_hours} billed hr(s) -> Four-wheeler fee: ₹{fee}")
    else:
        print("Please enter a valid non-negative integer for minutes.")

    # Quick verification for 45, 60, 61, and 600 minutes (four-wheeler)
    print("\n=== Sample Four-Wheeler Minute Checks ===")
    for mins in (45, 60, 61, 600):
        hrs = hours_from_minutes(mins)
        print(f"{mins:3d} min -> {hrs:2d} hr(s) -> ₹{calculate_fee('four-wheeler', hrs)}")


if __name__ == "__main__":
    main()