"""
===========================================================
Skill Nexus AI & ML Internship
Week 1 Assignment
Name : Chandra Prakash R
Language : Python
===========================================================
"""

print("=" * 60)
print("      SKILL NEXUS - WEEK 1 PYTHON ASSIGNMENT")
print("=" * 60)

# ----------------------------------------------------------
# 1. VARIABLES & DATA TYPES
# ----------------------------------------------------------
print("\n1. VARIABLES & DATA TYPES")

name = "Chandra Prakash"
age = 20
cgpa = 8.25
is_student = True

print("Name :", name)
print("Age :", age)
print("CGPA :", cgpa)
print("Student :", is_student)

# ----------------------------------------------------------
# 2. ARITHMETIC OPERATORS
# ----------------------------------------------------------
print("\n2. ARITHMETIC OPERATORS")

a = 25
b = 10

print("Addition :", a + b)
print("Subtraction :", a - b)
print("Multiplication :", a * b)
print("Division :", a / b)
print("Floor Division :", a // b)
print("Modulus :", a % b)
print("Power :", a ** b)

# ----------------------------------------------------------
# 3. COMPARISON OPERATORS
# ----------------------------------------------------------
print("\n3. COMPARISON OPERATORS")

print(a > b)
print(a < b)
print(a == b)
print(a != b)

# ----------------------------------------------------------
# 4. LOGICAL OPERATORS
# ----------------------------------------------------------
print("\n4. LOGICAL OPERATORS")

x = True
y = False

print("AND :", x and y)
print("OR :", x or y)
print("NOT :", not x)

# ----------------------------------------------------------
# 5. IF ELSE
# ----------------------------------------------------------
print("\n5. IF ELSE")

marks = 87

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Grade :", grade)

# ----------------------------------------------------------
# 6. FOR LOOP
# ----------------------------------------------------------
print("\n6. FOR LOOP")

for i in range(1, 11):
    print(i, end=" ")

print()

# ----------------------------------------------------------
# 7. WHILE LOOP
# ----------------------------------------------------------
print("\n7. WHILE LOOP")

count = 1

while count <= 5:
    print("Iteration", count)
    count += 1

# ----------------------------------------------------------
# 8. FUNCTIONS
# ----------------------------------------------------------
print("\n8. FUNCTIONS")

def add(a, b):
    return a + b

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print("Addition :", add(20, 30))
print("Factorial of 5 :", factorial(5))

# ----------------------------------------------------------
# 9. LIST
# ----------------------------------------------------------
print("\n9. LIST")

languages = ["Python", "Java", "C++"]

languages.append("JavaScript")
languages.remove("Java")

print(languages)

# ----------------------------------------------------------
# 10. TUPLE
# ----------------------------------------------------------
print("\n10. TUPLE")

colors = ("Red", "Green", "Blue")

print(colors)
print(colors[1])

# ----------------------------------------------------------
# 11. SET
# ----------------------------------------------------------
print("\n11. SET")

numbers = {1, 2, 3, 4, 5}

numbers.add(6)
numbers.remove(3)

print(numbers)

# ----------------------------------------------------------
# 12. DICTIONARY
# ----------------------------------------------------------
print("\n12. DICTIONARY")

student = {
    "Name": "Chandra",
    "Department": "ECE",
    "CGPA": 8.25,
    "College": "KIOT"
}

for key, value in student.items():
    print(key, ":", value)

# ----------------------------------------------------------
# 13. STRING OPERATIONS
# ----------------------------------------------------------
print("\n13. STRING OPERATIONS")

text = "Artificial Intelligence"

print(text.upper())
print(text.lower())
print(text.replace("Artificial", "Machine"))
print(len(text))

# ----------------------------------------------------------
# 14. FILE HANDLING
# ----------------------------------------------------------
print("\n14. FILE HANDLING")

file = open("week1_output.txt", "w")

file.write("Skill Nexus AI & ML Internship\n")
file.write("Week 1 Assignment Completed Successfully\n")

file.close()

print("File Created Successfully")

# ----------------------------------------------------------
# 15. EXCEPTION HANDLING
# ----------------------------------------------------------
print("\n15. EXCEPTION HANDLING")

try:
    num = 10
    result = num / 2
    print("Result :", result)
except ZeroDivisionError:
    print("Cannot divide by zero")

# ----------------------------------------------------------
# 16. MINI PROJECT
# ----------------------------------------------------------
print("\n16. MINI PROJECT")
print("-" * 40)

products = {
    "Laptop": 55000,
    "Mouse": 600,
    "Keyboard": 1200,
    "Headphones": 1800
}

total = 0

for product, price in products.items():
    print(product.ljust(15), "₹", price)
    total += price

gst = total * 0.18
final_amount = total + gst

print("-" * 40)
print("Subtotal :", total)
print("GST (18%) :", gst)
print("Total Bill :", final_amount)

# ----------------------------------------------------------
# 17. PATTERN
# ----------------------------------------------------------
print("\n17. STAR PATTERN")

for i in range(1, 6):
    print("*" * i)

# ----------------------------------------------------------
# 18. PRIME NUMBER CHECK
# ----------------------------------------------------------
print("\n18. PRIME NUMBER")

num = 29
prime = True

for i in range(2, num):
    if num % i == 0:
        prime = False
        break

if prime:
    print(num, "is Prime")
else:
    print(num, "is Not Prime")

# ----------------------------------------------------------
# 19. FIBONACCI
# ----------------------------------------------------------
print("\n19. FIBONACCI SERIES")

a = 0
b = 1

for i in range(10):
    print(a, end=" ")
    a, b = b, a + b

print()

# ----------------------------------------------------------
# 20. FINAL MESSAGE
# ----------------------------------------------------------
print("\n" + "=" * 60)
print(" WEEK 1 ASSIGNMENT COMPLETED SUCCESSFULLY ")
print("=" * 60)
