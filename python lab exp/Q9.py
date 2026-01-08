# Create a list of 5 numbers entered by the user. Perform the following: 
 # 1. Display the list. 
# 2. Add a new number to the list. 
# 3. Sort the list in ascending order. 
# 4. Remove a number entered by the user. 
# Use append(), sort(), and remove() methods.

numbers = []

for i in range(5):
    num = int(input("Enter number: "))
    numbers.append(num)

print("List:", numbers)

new_num = int(input("Enter a number to add: "))
numbers.append(new_num)
print("List after adding new number:", numbers)

numbers.sort()
print("Sorted list:", numbers)

remove_num = int(input("Enter a number to remove: "))

if remove_num in numbers:
    numbers.remove(remove_num)
    print("List after removal:", numbers)
else:
    print("Number not found in the list")
