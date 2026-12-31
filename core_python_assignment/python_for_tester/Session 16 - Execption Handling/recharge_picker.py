#Session 16 - Execption Handling Tasks

#1.Write 'recharge_picker.py' with a dictionary of five fictional recharge plans (keys 1 to 5; each has a name, price in ₹, validity_days and data_gb_per_day), print them, then ask for a plan number in a `while True` loop with try/except ValueError that re-asks until a whole number is entered. Hint: Put only the `int(input(...))` line inside try and use `break` after a successful conversion.</p>

#2.Extend 'recharge_picker.py' with separate except blocks: KeyError when the number is not a plan key, and ZeroDivisionError when cost per day is calculated for a 'Trial' plan whose validity_days is 0 (make it the fifth plan). Each prints a different friendly message. Hint: `plans[number]` raises KeyError for a missing key. Constraint: Do not use a bare except.</p>

#3.Add mobile validation to 'recharge_picker.py' by raising your own error: if the number is not 10 digits or does not start with 6, 7, 8 or 9, use `raise ValueError('Invalid mobile number')` and catch it in the calling try block to re-ask. Test with '9825012345', '5825012345', '98250' and 'abcdefghij'. Constraint: Do not create custom exception classes.</p>

#4.Finish 'recharge_picker.py' by adding `else` (print 'Recharge successful' with plan and mobile) and `finally` (print 'Thank you for using' plus your fictional app name) to the main try block. Run it for plan 2 with a valid mobile, plan 9, the text 'two', plan 5 (Trial), and mobile '12345', and paste the outputs as comments.</p>

#Coding


APP_NAME = "ZapNet Recharge"

# Task 1 & 2: Five fictional recharge plans (plan 5 is Trial with validity_days = 0)
plans = {
    1: {"name": "Starter Pack", "price": 149, "validity_days": 20, "data_gb_per_day": 1.0},
    2: {"name": "Smart Saver", "price": 239, "validity_days": 28, "data_gb_per_day": 1.5},
    3: {"name": "Stream Plus", "price": 349, "validity_days": 28, "data_gb_per_day": 2.0},
    4: {"name": "Annual Lite", "price": 1799, "validity_days": 365, "data_gb_per_day": 1.5},
    5: {"name": "Trial", "price": 19, "validity_days": 0, "data_gb_per_day": 1.0},
}


def show_plans(plan_dict):
    """Print available recharge plans."""
    print(f"\n=== {APP_NAME} Plans ===")
    for plan_id, info in plan_dict.items():
        print(
            f"{plan_id}. {info['name']} - ₹{info['price']} | "
            f"{info['validity_days']} days | {info['data_gb_per_day']} GB/day"
        )


def prompt_plan_number():
    """Ask for a plan number until a valid integer is entered."""
    while True:
        try:
            plan_number = int(input("Enter plan number (1-5): ").strip())
        except ValueError:
            print("Please enter a valid whole number for the plan.")
            continue
        break
    return plan_number


def validate_mobile(mobile):
    """Validate 10-digit Indian mobile number starting with 6, 7, 8, or 9."""
    cleaned = mobile.strip()
    if len(cleaned) != 10 or not cleaned.isdigit() or cleaned[0] not in ("6", "7", "8", "9"):
        raise ValueError("Invalid mobile number")
    return cleaned


def prompt_valid_mobile():
    """Re-ask for a mobile number until validation succeeds."""
    while True:
        try:
            mobile = validate_mobile(input("Enter 10-digit mobile number: "))
        except ValueError as err:
            print(f"{err}. Must be 10 digits starting with 6, 7, 8, or 9.")
            continue
        return mobile


def process_recharge(plan_number=None, mobile=None):
    """Process a recharge using explicit KeyError, ZeroDivisionError, ValueError, else, and finally."""
    if plan_number is None:
        plan_number = prompt_plan_number()

    selected_plan = None
    valid_mobile = None

    try:
        selected_plan = plans[plan_number]  # Raises KeyError for missing key
        cost_per_day = selected_plan["price"] / selected_plan["validity_days"]  # ZeroDivisionError on Trial

        if mobile is None:
            valid_mobile = prompt_valid_mobile()
        else:
            valid_mobile = validate_mobile(mobile)
    except KeyError:
        print(f"Plan #{plan_number} does not exist. Please pick a plan from 1 to 5.")
    except ZeroDivisionError:
        print(
            f"Cannot compute cost per day for '{selected_plan['name']}' "
            f"because validity_days is 0."
        )
    except ValueError as err:
        print(f"{err}: '{mobile}' is not a valid 10-digit mobile number.")
    else:
        print(
            f"Recharge successful: {selected_plan['name']} (₹{selected_plan['price']}, "
            f"₹{cost_per_day:.2f}/day) activated for {valid_mobile}."
        )
    finally:
        print(f"Thank you for using {APP_NAME}")


def run_mobile_validation_samples():
    """Test required sample mobile numbers from Task 3."""
    print("\n=== Task 3: Mobile Validation Samples ===")
    for sample in ("9825012345", "5825012345", "98250", "abcdefghij"):
        try:
            checked = validate_mobile(sample)
            print(f"{sample!r} -> Valid ({checked})")
        except ValueError as err:
            print(f"{sample!r} -> {err}")


def run_required_runs():
    """Run the 5 required scenarios from Task 4."""
    print("\n--- Run 1: Plan 2 with valid mobile ---")
    process_recharge(2, "9825012345")

    print("\n--- Run 2: Plan 9 (unknown) ---")
    process_recharge(9, "9825012345")

    print("\n--- Run 3: Text 'two' (ValueError) ---")
    try:
        plan_num = int("two")
        process_recharge(plan_num, "9825012345")
    except ValueError:
        print("Invalid plan input 'two': please enter a whole number.")
        print(f"Thank you for using {APP_NAME}")

    print("\n--- Run 4: Plan 5 (Trial, ZeroDivisionError) ---")
    process_recharge(5, "9825012345")

    print("\n--- Run 5: Plan 2 with invalid mobile '12345' ---")
    process_recharge(2, "12345")


if __name__ == "__main__":
    show_plans(plans)
    run_mobile_validation_samples()
    run_required_runs()

