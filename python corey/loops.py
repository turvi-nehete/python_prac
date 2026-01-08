
nums=[1,2,3,4,5]
for num in nums:
    for letter in'abc':
        print(num,letter)

for i in range(1, 10):
    print(i)


test='Test String'
def find_index(to_search, target):
    for i,value in enumerate(to_search):
       if value ==target:
         return i

x=0
while x <10:
    print(x)
    x+=1


for letter in "hello":
    print(letter)

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# From 0 to 4
for i in range(5):
    print(i)

# From 2 to 6
for i in range(2, 7):
    print(i)

# With step (2 to 10 with step of 2)
for i in range(2, 11, 2):
    print(i)

student = {"name": "Alice", "age": 20}

# Loop over keys
for key in student:
    print(key)

# Loop over key-value pairs
for key, value in student.items():
    print(key, value)

# Loop over values only
for value in student.values():
    print(value)

fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(index, fruit)
#get index plus value

for i in range(3):
    for j in range(2):
        print(i, j)

