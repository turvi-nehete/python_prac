# Ask the user for a number and determine whether it is even or odd. Display an appropriate 
# message. 
# 1. Use if-else decision-making statements. 
# 2. Use modulus operator (%) for the check. 
# 3. Print clear output. 

number= int(input("enter a number"))

if(number == 0 ):
  print("number is neither nor odd")
elif (number%2 == 0):
 print("number is even")
elif (number%2 != 0):
 print("number is odd")

