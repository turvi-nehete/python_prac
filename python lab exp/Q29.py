# // Write a Python program that: 
# // 1. Accepts a string input from the user. 
# // 2. Writes the string into a text file. 
# // 3. Then reads and displays the contents of the file. 
# // 4. Handle exceptions like FileNotFoundError and IOError. 
# // Use open(), write(), and read() functions. 
# // Include try-except-finally blocks for error handling. 

filename= "output.txt"

try:
    text= input("enter some text:")

    f= open(filename,"w")
    f.write(text)
    f.close

    f=open(filename,"r")
    content=f.read()
    print("file contents:")
    print(content)
    f.close()

except FileNotFoundError:
    print("file not found")
except IOError:
    print("an I/O error occured")
finally:
    print("program finished")

    