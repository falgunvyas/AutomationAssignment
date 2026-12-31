#3. Finish 'member_profile.py' by showing dynamic typing: set `locker_number` to the int 14, then to the string 'L-14', printing its `type()` after each change. Then run the program for two different fictional members by editing the values, and paste both outputs as comments at the end of the file. Hint: A variable can be re-assigned to a value of another type at any time.</p>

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

# Part 3: Dynamic typing demonstration on locker_number
locker_number = 14
print("locker_number (int):", locker_number, type(locker_number))

locker_number = "L-14"
print("locker_number (str):", locker_number, type(locker_number))

