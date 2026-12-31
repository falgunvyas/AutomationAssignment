#Tasks
#1. Suppose you have two sets: watched_movies = {'RRR', 'Jawan', 'KGF', 'Pathaan'} and trending_movies = {'Jawan', 'Pathaan', 'Animal', 'Salaar'}. Write code to find and print the movies you have watched that are also trending, like BookMyShow's 'Trending Now' badge.


#2. <p>Create 'squad_register.py' that stores 11 players of a fictional team as a list of tuples `(name, role, jersey_number)` and prints each player by unpacking the tuple in a for loop. Then change one player's jersey number and print the squad again. Hint: Tuples are immutable, so `player[2] = 9` fails; convert the tuple to a list, edit it, convert back with `tuple()` and store it in the list.</p>

#3.<p>Add one over to 'squad_register.py' as a tuple of six ball results such as ('1', '0', '4', 'W', '6', '0'). Use `count()` to count wickets and `index()` to print 'Wicket on ball N' for the first wicket, and print 'No wicket' for an over without one. Hint: `index()` stops the program when the value is missing, so test `count()` first. Test with two different overs.</p>

#4.<p>Add two sets to 'squad_register.py', `t20_squad` and `odi_squad` with 14 fictional names each and at least 6 names in common. Print the players in both formats using `&`, only in T20 using `-`, and in either format using `|`, each sorted with `sorted()`. Hint: Sets have no order, so `sorted(some_set)` gives a list you can print neatly.</p>

#5. <p>Finish 'squad_register.py' with a match summary: from a list of 12 recorded dismissals (for example 'bowled', 'caught', 'lbw', with repeats), use `set()` to print the distinct dismissal types in alphabetical order and the number of distinct types. Run the whole program and paste the final output as comments at the end of the file.</p>

#coding

watched_movies = {"RRR", "Jawan", "KGF", "Pathaan"}
trending_movies = {"Jawan", "Pathaan", "Animal", "Salaar"}

# Intersection (&) finds elements present in both sets
trending_watched = watched_movies & trending_movies

print("Trending Now (watched by you):", sorted(trending_watched))

#Complete squad_register.py

# Task 2: Squad register as a list of tuples (name, role, jersey_number)
squad = [
    ("Aarav Mehta", "Batsman", 18),
    ("Rohan Kulkarni", "Batsman", 45),
    ("Vikram Nair", "Wicketkeeper", 7),
    ("Kabir Sharma", "All-rounder", 33),
    ("Devansh Patel", "All-rounder", 8),
    ("Siddharth Rao", "Bowler", 99),
    ("Ishaan Verma", "Bowler", 12),
    ("Pranav Joshi", "Bowler", 24),
    ("Nikhil Iyer", "Batsman", 55),
    ("Harshvardhan Deshmukh", "All-rounder", 19),
    ("Manav Choudhary", "Bowler", 77),
]

print("=== Initial Squad Register ===")
for idx, (name, role, jersey_number) in enumerate(squad, start=1):
    print(f"{idx:2d}. {name} | {role} | Jersey #{jersey_number}")

# Tuples are immutable, so convert index 2 (Vikram Nair) to a list, update, and convert back
name, role, _ = squad[2]
updated_player = list(squad[2])
updated_player[2] = 9
squad[2] = tuple(updated_player)

print("\n=== Updated Squad Register (Jersey Change) ===")
for idx, (name, role, jersey_number) in enumerate(squad, start=1):
    print(f"{idx:2d}. {name} | {role} | Jersey #{jersey_number}")

# Task 3: Over analysis using tuple methods count() and index()
over_1 = ("1", "0", "4", "W", "6", "0")
over_2 = ("2", "1", "0", "4", "1", "1")


def analyze_over(over_label, over_balls):
    wickets = over_balls.count("W")
    print(f"\n{over_label}: {over_balls} -> Wickets: {wickets}")
    if wickets > 0:
        first_wicket_ball = over_balls.index("W") + 1
        print(f"Wicket on ball {first_wicket_ball}")
    else:
        print("No wicket")


print("\n=== Over Analysis ===")
analyze_over("Over 1", over_1)
analyze_over("Over 2", over_2)

# Task 4: Format squad comparisons with sets (&, -, |)
t20_squad = {
    "Aarav Mehta",
    "Rohan Kulkarni",
    "Vikram Nair",
    "Kabir Sharma",
    "Devansh Patel",
    "Siddharth Rao",
    "Ishaan Verma",
    "Raghav Menon",
    "Tanmay Gupta",
    "Yash Bansal",
    "Kunal Kapoor",
    "Aditya Sen",
    "Varun Gill",
    "Samarth Dubey",
}

odi_squad = {
    "Aarav Mehta",
    "Rohan Kulkarni",
    "Vikram Nair",
    "Kabir Sharma",
    "Devansh Patel",
    "Siddharth Rao",
    "Pranav Joshi",
    "Nikhil Iyer",
    "Harshvardhan Deshmukh",
    "Manav Choudhary",
    "Chetan Kulkarni",
    "Deepak Yadav",
    "Gaurav Tiwari",
    "Rishabh Pandey",
}

both_formats = sorted(t20_squad & odi_squad)
only_t20 = sorted(t20_squad - odi_squad)
either_format = sorted(t20_squad | odi_squad)

print("\n=== Format Squad Comparison ===")
print("In both T20 & ODI:", both_formats)
print("Only in T20:", only_t20)
print("In either format:", either_format)

# Task 5: Match summary - distinct dismissal types
dismissals = [
    "caught",
    "bowled",
    "lbw",
    "caught",
    "run out",
    "bowled",
    "stumped",
    "caught",
    "lbw",
    "hit wicket",
    "caught",
    "bowled",
]

distinct_dismissals = sorted(set(dismissals))
print("\n=== Match Dismissal Summary ===")
print("Distinct dismissals (alphabetical):", distinct_dismissals)
print("Number of distinct dismissal types:", len(distinct_dismissals))

