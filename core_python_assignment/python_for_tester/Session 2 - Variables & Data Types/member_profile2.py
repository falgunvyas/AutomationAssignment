#2. Extend 'member_profile.py' with a constant `JOINING_FEE` set to 500 and written in capitals, trainer details assigned on one line with multiple assignment (`trainer_name, trainer_shift = ...`), and two visit counters `visits_week1` and `visits_week2` set to 0 with chained assignment. Print all of them with labels. Constraint: Use snake_case for every variable except the constant.


#coding

# Part 1: Six core variables for one fictional member
member_name = "Aarav Mehta"
age = 26
monthly_fee = 1499.50
plan = "Annual Strength"
is_active = True
locker_number = None

print("member_name:", member_name, type(member_name))
print("age:", age, type(age))
print("monthly_fee:", monthly_fee, type(monthly_fee))
print("plan:", plan, type(plan))
print("is_active:", is_active, type(is_active))
print("locker_number:", locker_number, type(locker_number))

# Part 2: Constant, multiple assignment, and chained assignment
JOINING_FEE = 500
trainer_name, trainer_shift = "Rohan Desai", "Morning"
visits_week1 = visits_week2 = 0

print("Joining Fee:", JOINING_FEE)
print("Trainer Name:", trainer_name)
print("Trainer Shift:", trainer_shift)
print("Visits Week 1:", visits_week1)
print("Visits Week 2:", visits_week2)
