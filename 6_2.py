
# Dynamic Nested List

students = []

n = int(input("Enter number of students: "))

# Create Student Records
for i in range(n):

    print("\nEnter Student Details")

    name = input("Enter Student Name: ")

    marks = []

    for j in range(2):
        mark = int(input("Enter Marks: "))
        marks.append(mark)

    students.append([name, marks])

# Shallow Copy
new_students = students.copy()

print("\nOriginal Records:", students)
print("Copied Records:", new_students)

# Modify Inner List
if len(new_students) > 0:

    new_marks = int(input("\nEnter New Marks for First Student: "))

    new_students[0][1][0] = new_marks

    print("\nAfter Inner Modification:")
    print("Original:", students)
    print("Copied:", new_students)

# Add New Student Dynamically
name = input("\nEnter New Student Name: ")

marks = []

for j in range(2):
    mark = int(input("Enter Marks: "))
    marks.append(mark)

new_students.append([name, marks])

print("\nAfter Adding New Student:")
print("Original:", students)
print("Copied:", new_students)
