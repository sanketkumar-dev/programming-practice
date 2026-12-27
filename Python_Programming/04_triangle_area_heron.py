# Q4. Write a Python program to calculate the Area of a Triangle
# where its three sides a, b, c are given.
# s = (a + b + c) / 2
# Area = square root of s(s-a)(s-b)(s-c)
# Write the program without using function.

import math

# Taking three sides as input
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

# Calculating semi-perimeter
s = (a + b + c) / 2

# Calculating area using Heron's formula
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

# Displaying result
print("Area of Triangle =", area)