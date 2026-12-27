# Q10. Write a Python program to solve a quadratic equation
# for real numbers.
# Quadratic equation: ax^2 + bx + c = 0

import math

# Taking coefficients as input
a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))
c = float(input("Enter value of c: "))

# Calculating discriminant
d = b * b - 4 * a * c

# Checking the nature of roots
if d > 0:
    root1 = (-b + math.sqrt(d)) / (2 * a)
    root2 = (-b - math.sqrt(d)) / (2 * a)

    print("Two real and different roots:")
    print("Root 1 =", root1)
    print("Root 2 =", root2)

elif d == 0:
    root = -b / (2 * a)

    print("Two real and equal roots:")
    print("Root 1 =", root)
    print("Root 2 =", root)

else:
    print("No real roots.")