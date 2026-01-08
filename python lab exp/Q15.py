# Write a Python program with a function calculate_average(numbers) that accepts a list of 
# numbers and returns the average. 
# 1. Define and call user-defined function. 
# 2. Use input from the user.  

def calculate_average(numbers):
 return sum(numbers) / len(numbers)

nums = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter number: "))
    nums.append(num)

avg = calculate_average(nums)
print("Average:", avg)

