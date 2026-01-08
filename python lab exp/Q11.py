# Ask the user for 3 keys and their corresponding values to create a dictionary. Then: 
# 1. Display all keys and values separately. 
# 2. Access and print the value for a specific key entered by the user. 
# Use keys(), values(), and indexing methods. 


data = {}

for i in range(3):
    key = input("Enter key: ")
    value = input("Enter value: ")
    data[key] = value

print("Keys:", data.keys())
print("Values:", data.values())

search = input("Enter a key to search: ")

if search in data:
    print("Value:", data[search])
else:
    print("Key not found")
