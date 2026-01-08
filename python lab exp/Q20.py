# Write a program to find the maximum number in a list using reduce() and a lambda function 
# (without using built-in max()). 
# 1. Use reduce() and lambda. 
# 2. Print the maximum number found. 

from functools import reduce

nums = list(map(int, input("Enter numbers: ").split()))

#reduce() is used to combine all elements of a list into a single value.
max = reduce(lambda a, b: b if a < b else a, nums)
print("MAX :",max)