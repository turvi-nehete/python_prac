# Create a dictionary to store the student’s name, roll number, and marks. Allow the user to: 
# 1. Update marks. 
# 2. Add a new field like 'grade'. 
# 3. Delete the roll number field. 
# Use dictionary update(), del, and standard dictionary methods. 


student = {
    "name": input("Enter student name: "),
    "roll_no": int(input("Enter roll number: ")),
    "marks": int(input("Enter marks: "))
}

new_marks = int(input("Enter updated marks: "))
student.update({"marks": new_marks})
print("After updating marks:", student)

grade = input("Enter grade: ")
student.update({"grade": grade})
print("After adding grade:", student)

del student["roll_no"]
print("After deleting roll number:", student)
