# Create a recursive function to print the Fibonacci series up to n terms. 
# 1. Define a recursive function fibonacci(n). 
# 2. Use if-else for recursion base condition. 

def fibonacci(n):
 if n <= 1:
  return n
 return fibonacci(n-1) + fibonacci(n-2)

n = int(input("Enter terms: "))

for i in range(n):
 print(fibonacci(i), end=" ")