 
# Write a Python program that counts the number of words in a user-entered sentence. 
# 1. Use the split() method. 
# 2. Print the total word count. 

word= input("enter a sentence")
result= word.split()
print(result)
print("length: ",len(result))