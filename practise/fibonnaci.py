def fibonnaci(n):
    if n<=1:
        return n
    return fibonnaci(n-1)+fibonnaci(n-2)

n=int(input("enter terms"))

for i in range(n):
    print(fibonnaci(i),end=" ")