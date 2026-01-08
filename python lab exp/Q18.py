# Create a list of numbers. Use the filter() function and a lambda function to extract only the 
# even numbers into a new list. 
# 1. Use filter() and lambda. 
# 2. Print both the original and filtered lists. 

nums = list(map(int, input("Enter numbers: ").split()))
evens = list(filter(lambda x: x % 2 == 0, nums))
print("Original:", nums)
print("Even numbers:", evens)
