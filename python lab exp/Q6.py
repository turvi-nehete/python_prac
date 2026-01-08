# Ask the user to input a string and check whether the string is a palindrome (reads the same 
# forwards and backwards). 
# 1. Ignore case (use .lower()). 
# 2. Use decision-making (if-else) based on comparison.

s = input("Enter a string: ")
s = s.lower()

if s == s[::-1]:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")
