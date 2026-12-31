#1.Write 'cricket_scorecard.py' with a list `batters` of 11 fictional player names and a list `runs` of 11 integers (including one 0 and one score above 50) for a team you name, then use a for loop over `range(len(batters))` to print one scorecard line per batter. Hint: `batters[i]` and `runs[i]` with the same i belong to the same player.</p>

#2.Update the batting order in 'cricket_scorecard.py' with list methods: append a 12th name as an impact player with 18 runs, insert another player at index 1, remove one player by name together with his runs, and pop the last entry from both lists. Print both lists afterwards. Hint: `remove()` takes a value, `pop()` takes an index; keep the two lists in step.</p>

#3.Add match statistics to 'cricket_scorecard.py': total with `sum()`, highest score with `max()` and the player who scored it using `index()`, lowest score with `min()`, the count of scores of 50 or more, and the average rounded to 2 decimals. Hint: `runs.index(max(runs))` returns the first position if two scores tie.</p>

#4.Finish 'cricket_scorecard.py' with a top-three list: make a sorted copy of `runs` with `sorted(runs, reverse=True)`, slice its first three scores, and print each with the batter's name found using `index()`. Run it for two different teams and paste both outputs as comments. Hint: `runs.sort()` changes the list and returns None. Constraint: Keep all scores distinct so `index()` finds the right player.</p>

def run_scorecard(team_name: str, batters: list[str], runs: list[int]) -> None:
    print(f"=== {team_name} Scorecard (Initial 11) ===")
    # Task 1: Loop over range(len(batters))
for i in range(len(batters)):
    print(f"{i + 1:>2}. {batters[i]:<18} {runs[i]:>3}")

# Task 2: Synchronized list updates
batters.append("Rohan Joshi")      # Impact player
runs.append(18)

batters.insert(1, "Karan Patel")   # Insert at index 1
runs.insert(1, 44)

removed_batter = "Dev Shah"        # Remove by name + matching runs
removed_index = batters.index(removed_batter)
batters.pop(removed_index)
runs.pop(removed_index)

batters.pop()                      # Pop last entry from both lists
runs.pop()

print("\nUpdated batters:", batters)
print("Updated runs:   ", runs)

# Task 3: Match statistics
total_runs = sum(runs)
highest_runs = max(runs)
highest_batter = batters[runs.index(highest_runs)]
lowest_runs = min(runs)
fifties_count = sum(1 for score in runs if score >= 50)
average_runs = round(total_runs / len(runs), 2)

print("\nMatch Statistics:")
print(f"Total Runs:      {total_runs}")
print(f"Highest Score:   {highest_runs} by {highest_batter}")
print(f"Lowest Score:    {lowest_runs}")
print(f"50+ Scores:      {fifties_count}")
print(f"Average Runs:    {average_runs}")

# Task 4: Top 3 scores using sorted() copy + slicing + index()
top_three_runs = sorted(runs, reverse=True)[:3]
print("\nTop 3 Batters:")
for rank, score in enumerate(top_three_runs, start=1):
    batter_name = batters[runs.index(score)]
    print(f"{rank}. {batter_name} - {score}")
print()


# Team 1: Vadodara Strikers (all runs distinct)
team1_batters = [
    "Aarav Mehta", "Priya Desai", "Dev Shah", "Neha Trivedi",
    "Harsh Solanki", "Pooja Parmar", "Siddharth Rana", "Ananya Gohil",
    "Yash Vyas", "Kunal Bhatt", "Meera Nair"
]
team1_runs = [67, 32, 14, 53, 0, 29, 41, 8, 19, 23, 5]

# Team 2: Surat Warriors (all runs distinct)
team2_batters = [
    "Riya Patel", "Vikram Jadeja", "Nikhil Modi", "Tanvi Chokshi",
    "Manav Kapadia", "Ishita Dave", "Arjun Barot", "Kavya Thakkar",
    "Pranav Joshi", "Diya Shukla", "Omkar Raval"
]
team2_runs = [74, 11, 26, 0, 58, 37, 4, 16, 49, 22, 9]

run_scorecard("Vadodara Strikers", team1_batters, team1_runs)
run_scorecard("Surat Warriors", team2_batters, team2_runs)

