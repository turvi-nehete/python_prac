# Write a Python program to input a list of numbers from the user and use map() with a lambda 
# function to create a new list containing the squares of the numbers. 
# 1. Use map() and lambda. 
# 2. Print the original and squared lists. 

# map(function, iterable)
# function → what to do to each element
# iterable → list / tuple / etc.  func to be applied to each element of this

# lambda x: x * x
# x → input
# x * x → output
# No def, no function name

# Takes multiple numbers in one line, splits them acc to spaces, converts them to integers, converts map object into a list.
numbers = list(map(int, input("Enter numbers: ").split()))

# Create a new list of squares using map() and lambda
squares = list(map(lambda x: x * x, numbers))

# Print original and squared lists
print("Original list:", numbers)
print("Squared list:", squares)
