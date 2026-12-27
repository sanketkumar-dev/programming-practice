# Q2. Write a Python program to input the length and breadth
# of a rectangle and calculate its area and perimeter.

# Taking input
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

# Calculating area and perimeter
area = length * breadth
perimeter = 2 * (length + breadth)

# Displaying results
print("Area of Rectangle =", area)
print("Perimeter of Rectangle =", perimeter)
