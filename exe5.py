# Exercise 5 - Simple Loan Calculator
print("=== Loan Calculator ===")

amount = float(input("Enter loan amount: $"))
years = int(input("Enter number of years: "))
rate = float(input("Enter interest rate (%): ")) / 100

# Simple interest calculation (beginner way)
total_interest = amount * rate * years
total_to_pay = amount + total_interest
monthly_payment = total_to_pay / (years * 12)

print("\nResults:")
print("You will pay total: $", round(total_to_pay, 2))
print("Monthly payment: $", round(monthly_payment, 2))