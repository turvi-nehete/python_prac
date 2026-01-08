#map(func u wanna apply to all, whom to apply)
from functools import reduce
numbers=list(map(int, input("enter multiple nums").split()))
print("numbers are :",numbers)

square=list(map(lambda x:x*x,numbers))
print("their squares:",square)

evens=list(filter(lambda x:x%2 ==0, numbers))
print("even no.s",evens)

sum=reduce(lambda a,b:a+b,numbers)
print("sum:",sum)

max=reduce(lambda a,b: a if a>b else b, numbers)
print("max:", max)
