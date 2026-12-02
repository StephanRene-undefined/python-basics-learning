# a back calculate simple interest based on principal amount, interest rate and time period
# formula for simple interest: SI = (P * R * T) / 100
principal_amount=float(input("Enter the principal amount: "))
interest_rate=float(input("Enter the interest rate (in %): "))
time_period=float(input("Enter the time period (in years): "))

simple_interest = (principal_amount * interest_rate * time_period) / 100
print("Simple Interest:", simple_interest)