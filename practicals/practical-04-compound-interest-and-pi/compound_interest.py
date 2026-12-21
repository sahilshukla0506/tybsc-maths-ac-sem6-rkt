def calculate_compound_interest(principal, rate, time):
    amount = principal * (1 + rate / 100) ** time
    compound_interest = amount - principal
    return round(amount, 2), round(compound_interest, 2)


principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in %): "))
time = float(input("Enter the time (in years): "))

amount, compound_interest = calculate_compound_interest(principal, rate, time)
print("\nCompound Interest Report:")
print(f"Final Amount: {amount}")
print(f"Compound Interest: {compound_interest}")
