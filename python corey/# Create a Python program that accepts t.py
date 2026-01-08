# Create a Python program that accepts two numbers from the user and performs basic arithmetic 
# operations (addition, subtraction, multiplication, division). Display the results with appropriate 
# labels. 
# 1. Use input() to read numbers. 
# 2. Use variables and expressions. 
# 3. Handle division carefully (no division by zero). 



a = float(input("Enter first number: "))
b = float(input("Enter second number: "))


print("Addition =", a + b)


print("Subtraction =", a - b)


print("Multiplication =", a * b)


if b != 0:
    print("Division =", a / b)
else:
    print("Division not possible (division by zero)")


