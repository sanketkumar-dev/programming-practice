# Q3. Write a Python program to input the radius of a circle
# and calculate its area and circumference.

# Taking radius as input
radius = float(input("Enter radius of circle: "))

# Value of pi
pi = 3.14159

# Calculating area and circumference
area = pi * radius * radius
circumference = 2 * pi * radius

# Displaying results
print("Area of Circle =", area)
print("Circumference of Circle =", circumference)