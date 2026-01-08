# Write a Python program that: 
# 1. Opens the file in read mode. 
# 2. Counts and prints the total number of words in the file. 
# 3. Handle any file errors using exception handling. 
# Use file reading methods (read() or readlines()). 
# Use split() to count words. 
# Use try-except to manage errors properly. 

filename="output.txt"

try:
        f=open(filename,"r")
        data=f.read()
        words=data.split()
        print("total words in file:", len(words))

except FileNotFoundError:
    print("file not found")
except IOError:
    print("an I/O error")
