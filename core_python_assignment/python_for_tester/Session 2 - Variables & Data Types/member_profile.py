# 1. Create 'member_profile.py' in your 'gym_manager' folder with six variables for one fictional member: `member_name` (str), `age` (int, 16 to 60), `monthly_fee` (float, such as 1499.50), `plan` (str), `is_active` (bool) and `locker_number` set to None. Print each variable's name, value and `type()` on one line. Hint: print() accepts several values separated by commas. Constraint: Do not use input() or arithmetic yet.</p>

#Code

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

# Part 3: Dynamic typing demonstration on locker_number
locker_number = 14
print("locker_number (int):", locker_number, type(locker_number))

locker_number = "L-14"
print("locker_number (str):", locker_number, type(locker_number))


#Bash for git bash command
#cd gym_manager
#python member_profile.py