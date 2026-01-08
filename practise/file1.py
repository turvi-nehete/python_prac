filename="output.txt"

try:
       text=input("enter text to be entered ")

       f=open(filename,"w")
       f.write(text)
       f.close

       f=open(filename,"r")
       print("file contents:")
       print(f.read())
       f.close
    

except FileNotFoundError:
       print("file not found")
except IOError:
       print("input output error")

finally:
       print("program ended")
