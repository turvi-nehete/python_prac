# Ask the user for a list of numbers. Use the reduce() function along with a lambda function to 
# compute the sum of all numbers. 
# 1. Import reduce from functools. 
# 2. Use lambda inside reduce(). 

from functools import reduce

nums = list(map(int, input("Enter numbers: ").split()))

#reduce() is used to combine all elements of a list into a single value.
total = reduce(lambda a, b: a + b, nums)
print("Sum:", total)
