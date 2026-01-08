# Create a 1D array of 5 integers entered by the user. Perform the following: 
 
# 1. Display the array elements. 
# 2. Find and display the sum of all elements. 
# 3. Find the maximum element. 
# Use array module or lists. 
# Use simple loops (for). 

arr = []
for i in range(5):
 arr.append(int(input("Enter number: ")))
 
print("Array:", arr)
print("Sum:", sum(arr))
print("Max:", max(arr))

