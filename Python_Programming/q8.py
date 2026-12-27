# Q8. Write a Python program to calculate Simple Interest.
# Formula: SI = (P * R * T) / 100
# Where P = Principal, R = Rate, T = Time.

# Taking input
p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))

# Calculating simple interest
si = (p * r * t) / 100

# Displaying result
print("Simple Interest =", si)