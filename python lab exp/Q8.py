# Create a program that asks the user to input a sentence and a character, then finds and prints: 
# 1. How many times that character appears (count() method). 
# 2. The first position where the character occurs (find() method). 

sentence= input("enter a sentence ")
char = input("enter a char to be searched ")

print("count:",sentence.count(char))
print("1st position:" , sentence.find(char))