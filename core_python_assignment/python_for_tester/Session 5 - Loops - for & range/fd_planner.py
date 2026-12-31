#1.Add a bar chart to 'fd_planner.py' using nested for loops: for each year print the year number, then one '#' for every ₹500 of interest earned that year. Hint: Use `interest // 500` as the inner range and `print('#', end='')` to stay on one line. Constraint: Do not use string repetition with `*`; use the inner loop.</p>

#2.Finish 'fd_planner.py' by adding a running total of all interest earned and printing it after the table. Test with (50000, 7.1, 5), (100000, 6.5, 3) and a tenure of 0, where an if prints 'No years to show' instead of a table. Paste the three outputs as comments at the end of the file.</p>

#3.Write 'fd_planner.py' that asks for a deposit in ₹, a yearly interest rate in % and a tenure in whole years, then uses a for loop with `range()` to print one row per year: year number, opening balance, interest and closing balance, compounded once a year. Hint: `range(1, years + 1)` starts at 1; the stop value is never included.</p>

#4.Extend 'fd_planner.py' with a second table showing the maturity amount for every rate from 6.0% to 8.0% in steps of 0.5% for the same deposit and tenure. Hint: `range()` accepts only integers, so loop over `range(60, 81, 5)` and divide each value by 10. Constraint: Do not type the five rates by hand.</p>

deposit = float(input("Deposit (₹): "))
annual_rate = float(input("Yearly interest rate (%): "))
years = int(input("Tenure (whole years): "))

if years <= 0:
    print("No years to show")
else:
    # Task 3 & Task 2: Yearly compounding table + running total interest
    balance = deposit
    total_interest = 0.0
    yearly_interests = []

    print("\nYear | Opening (₹) | Interest (₹) | Closing (₹)")
    print("-" * 50)

    for year in range(1, years + 1):
        opening = balance
        interest = opening * (annual_rate / 100.0)
        closing = opening + interest
        total_interest += interest
        yearly_interests.append((year, interest))
        balance = closing
        print(f"{year:>4} | {opening:>11.2f} | {interest:>12.2f} | {closing:>11.2f}")

    print(f"\nTotal Interest Earned: ₹{total_interest:.2f}")

    # Task 1: Nested for-loop bar chart (1 '#' per ₹500, no '*' repetition)
    print("\nInterest Bar Chart (1 '#' = ₹500):")
    for year, interest in yearly_interests:
        bars = int(interest // 500)
        print(f"Year {year:>2}: ", end="")
        for _ in range(bars):
            print("#", end="")
        print(f" ({interest:.2f})")

    # Task 4: Maturity comparison from 6.0% to 8.0% in 0.5% steps
    print("\nRate Sensitivity Table (Maturity Amount):")
    print("Rate (%) | Maturity (₹)")
    print("-" * 26)
    for rate_tenths in range(60, 81, 5):
        rate = rate_tenths / 10.0
        maturity = deposit * ((1.0 + rate / 100.0) ** years)
        print(f"{rate:>7.1f}% | {maturity:>12.2f}")

