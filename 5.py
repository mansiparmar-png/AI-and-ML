#Create nested student records; print records; calculate row totals; update/add records; find highest total
# Create Nested Student Records

students = {}

n = int(input("Enter number of students: "))

# Add Student Records
for i in range(n):

    print("\nEnter Student Details")

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")

    python = int(input("Enter Python Marks: "))
    java = int(input("Enter Java Marks: "))
    html = int(input("Enter HTML Marks: "))

    students[roll] = {
        "name": name,
        "python": python,
        "java": java,
        "html": html
    }

# Print All Records
print("\n----- Student Records -----")

for roll, data in students.items():

    print("\nRoll Number:", roll)
    print("Name:", data["name"])
    print("Python:", data["python"])
    print("Java:", data["java"])
    print("HTML:", data["html"])

# Calculate Row Totals
print("\n----- Student Total -----")

for roll, data in students.items():

    total = data["python"] + data["java"] + data["html"]

    data["total"] = total

    print(data["name"], "Total:", total)

# Update Student Record
roll = int(input("\nEnter Roll Number to Update: "))

if roll in students:

    students[roll]["name"] = input("Enter New Name: ")
    students[roll]["python"] = int(input("Enter New Python Marks: "))
    students[roll]["java"] = int(input("Enter New Java Marks: "))
    students[roll]["html"] = int(input("Enter New HTML Marks: "))

    print("Record Updated Successfully")

else:
    print("Student Not Found")

# Add New Student
roll = int(input("\nEnter New Student Roll Number: "))

if roll not in students:

    name = input("Enter Name: ")
    python = int(input("Enter Python Marks: "))
    java = int(input("Enter Java Marks: "))
    html = int(input("Enter HTML Marks: "))

    students[roll] = {
        "name": name,
        "python": python,
        "java": java,
        "html": html
    }

    print("New Student Added Successfully")

else:
    print("Roll Number Already Exists")

# Find Highest Total
highest = -1
topper = ""

for roll, data in students.items():

    total = data["python"] + data["java"] + data["html"]

    if total > highest:
        highest = total
        topper = data["name"]

print("\n----- Highest Marks -----")
print("Topper:", topper)
print("Highest Total:", highest)

# Display Final Records
print("\n----- Final Student Records -----")

for roll, data in students.items():

    print(roll, data)
