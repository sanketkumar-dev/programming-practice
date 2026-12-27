# Q6. Write a Python program to input the marks of 5 subjects
# and calculate the total marks and percentage.

# Taking marks as input
m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))
m5 = float(input("Enter marks of subject 5: "))

# Calculating total marks
total = m1 + m2 + m3 + m4 + m5

# Calculating percentage
percentage = total / 5

# Displaying results
print("Total Marks =", total)
print("Percentage =", percentage, "%")