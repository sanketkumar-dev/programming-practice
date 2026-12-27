# Q9. Write a Python program to calculate Compound Interest.
# Formula: CI = P(1 + R/100)^T - P
# Where P = Principal, R = Rate, T = Time.

# Taking input
p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))

# Calculating compound interest
ci = p * (1 + r / 100) ** t - p

# Displaying result
print("Compound Interest =", ci)