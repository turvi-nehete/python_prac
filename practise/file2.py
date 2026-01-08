filename="output.txt"

try:
    f=open(filename,"r")
    content=f.read()
    words=content.split()
    print("total words:",len(words))

except FileNotFoundError:
    print("file not found")
except IOError:
    print("I/O error")

finally :
    print("program ended")