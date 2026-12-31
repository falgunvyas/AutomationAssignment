#1.Finish 'emi_schedule.py' by wrapping the whole program in a loop that asks 'Another loan? (Y/N)', repeats on Y, stops on N and re-asks on any other answer. Test with ₹2,00,000 at 10.5% and EMI ₹8,000, ₹50,000 at 12% and EMI ₹4,500, and ₹50,000 at 12% with EMI ₹300 (rejected). Paste outputs as comments.</p>

#2.Write 'emi_schedule.py' that asks for a loan amount, yearly rate (%) and fixed monthly EMI, then uses a while loop to print each month's interest, principal repaid and balance until the balance reaches 0. Monthly interest is balance × rate ÷ 12 ÷ 100. Hint: In the last month pay only what is left, using `min(emi, balance + interest)`. Constraint: Do not use a for loop.</p>

#3.Wrap each input in 'emi_schedule.py' in a `while True` loop that keeps asking until the value is valid: loan between ₹10,000 and ₹5,00,000, rate between 1 and 30, and EMI greater than the first month's interest. Leave each loop with `break`. Hint: An EMI below the first month's interest makes the loan never end, so check it before scheduling.</p>

#4.Make 'emi_schedule.py' use `continue` so it prints only every 6th month and the final month while the balance still updates every month. Add a safety `break` when the month count passes 360. Hint: Update the balance first, then test `month % 6 != 0 and balance > 0` to decide whether to `continue`.</p>

while True:
    # Task 3: Input validation using while True and break
    while True:
        loan = float(input("Loan amount (₹10,000 to ₹5,00,000): "))
        if 10000 <= loan <= 500000:
            break
        print("Invalid loan amount. Enter a value between ₹10,000 and ₹5,00,000.")

    while True:
        annual_rate = float(input("Yearly interest rate (1% to 30%): "))
        if 1 <= annual_rate <= 30:
            break
        print("Invalid rate. Enter a value between 1 and 30.")

    first_month_interest = loan * annual_rate / 12 / 100

    while True:
        emi = float(input(f"Monthly EMI (must be > {first_month_interest:.2f}): "))
        if emi > first_month_interest:
            break
        print("EMI too low: it must be greater than the first month's interest.")

    # Task 2 & Task 4: Amortization using while loop, continue, and 360-month break
    balance = loan
    month = 0

    print("\nMonth | Interest (₹) | Principal (₹) | Balance (₹)")
    print("-" * 54)

    while balance > 0:
        month += 1
        if month > 360:
            print("Safety limit reached (360 months). Stopping schedule.")
            break

        interest = balance * annual_rate / 12 / 100
        payment = min(emi, balance + interest)
        principal = payment - interest
        balance = balance - principal

        if balance < 1e-9:
            balance = 0.0

        if month % 6 != 0 and balance > 0:
            continue

        print(f"{month:>5} | {interest:>12.2f} | {principal:>13.2f} | {balance:>11.2f}")

    # Task 1: Outer repeat prompt (Y repeats, N exits, anything else re-asks)
    while True:
        choice = input("Another loan? (Y/N): ").strip().upper()
        if choice == "Y":
            repeat_loan = True
            break
        elif choice == "N":
            repeat_loan = False
            break
        else:
            print("Please enter Y or N.")

    if not repeat_loan:
        break


