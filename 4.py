# Create student records; add/update/delete;
#  search; merge dictionaries; 
#  find highest marks; character frequency.

 #Create Student Records

student = {
    "roll_no": 101,
    "name": "Mansi",
    "age": 21,
    "course": "MCA",
    "marks": 85
}

print("Student Records:")
print(student)

print("Name:", student["name"])
print("Marks:", student["marks"])


#Add New Data
student = {
    "name": "Mansi",
    "age": 21
}

student["city"] = "Rajkot"
student["marks"] = 85

print(student)

#Update Existing Data

student = {
    "name": "Mansi",
    "age": 21,
    "marks": 75
}

student["marks"] = 90

print("Updated Student:", student)

#Delete Data

student = {
    "name": "Mansi",
    "age": 21,
    "marks": 85
}

del student["age"]

print(student)

#Search in Dictionary
student = {
    "name": "Mansi",
    "age": 21,
    "marks": 85
}

search = input("Enter key to search: ")

if search in student:
    print("Key Found")
    print("Value:", student[search])
else:
    print("Key Not Found")

                            #Merge Two Dictionaries
student1 = {
    "name": "Mansi",
    "age": 21
}

student2 = {
    "city": "Rajkot",
    "marks": 85
}

student1.update(student2)

print("Merged Dictionary:", student1)

                        #Find Highest Marks
students = {
    "Mansi": 85,
    "Riya": 92,
    "Priya": 78,
    "Neha": 88
}

highest = max(students, key=students.get)

print("Student with Highest Marks:", highest)
print("Highest Marks:", students[highest])

#Character Frequency
text = input("Enter a string: ")

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character Frequency:")

for char, count in frequency.items():
    print(char, ":", count)
