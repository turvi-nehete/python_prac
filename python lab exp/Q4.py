# Create a Python program that accepts a student's score and prints their grade based on the 
# following: 
# 90 and above: A 
# 80–89: B 
# 70–79: C 
# 60–69: D 
# Below 60: F 
# Use if-elif-else statements. 
# Validate that the score entered is between 0 and 100. 

score = float(input("Enter students score"))
if(score >= 90  and score <=100):
    print("Grade A")
elif(score >=80 and score <=89):
    print("Grade B")
elif(score >=70 and score <=79):
    print("Grade C")
elif(score >=60 and score <=69):
    print("Grade D")
elif(score <= 60):
    print("FAIL")
else:
    print("INVALID OUTPUT")