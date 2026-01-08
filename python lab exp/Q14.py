# Create a 2D array (matrix) of size 3x3 where the user inputs the elements. Perform the 
# following: 
# 1. Display the matrix. 
# 2. Calculate the sum of each row and each column separately. 
# Use nested lists. 
# Use nested loops.

matrix = []
for i in range(3):
  row = []
  for j in range(3):
   row.append(int(input("Enter element: ")))
  matrix.append(row)

for row in matrix:
 print(row)

for i in range(3):
 print("Row sum:", sum(matrix[i]))

for j in range(3):
 col = 0
 for i in range(3):
  col += matrix[i][j]
 print("Column sum:", col)
