###########################Student Record Management###################################33

#Add, view, search, update and delete student records using lists/dictionaries; calculate marks and display records.


# Student Management System

students = []

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Marks")
    print("7. Exit")

choice = input("\nEnter Your Choice: ").strip()
    # Add Student
if choice == "1":

        roll = int(input("Enter Roll Number: "))

        found = False

        for student in students:
            if student["roll"] == roll:
                found = True

        if found:
            print("Roll Number Already Exists")

        else:
            name = input("Enter Student Name: ")

            marks = []

            for i in range(3):
                mark = int(input("Enter Subject Marks: "))
                marks.append(mark)

            student = {
                "roll": roll,
                "name": name,
                "marks": marks
            }

            students.append(student)

            print("Student Added Successfully")

   
    # View Students
    elif choice == "2":

        if not students:
            print("No Student Records Found")

        else:
            print("\n----- Student Records -----")

            for student in students:

                total = sum(student["marks"])
                average = total / len(student["marks"])

                print("\nRoll Number:", student["roll"])
                print("Name:", student["name"])
                print("Marks:", student["marks"])
                print("Total:", total)
                print("Average:", average)

                if any(mark < 35 for mark in student["marks"]):
                    print("Result: FAIL")
                else:
                    print("Result: PASS")

    # Search Student
elif choice == "3":

        roll = int(input("Enter Roll Number to Search: "))

        found = False

        for student in students:

            if student["roll"] == roll:

                print("\nStudent Found")
                print("Roll:", student["roll"])
                print("Name:", student["name"])
                print("Marks:", student["marks"])

                found = True
                break

        if not found:
            print("Student Not Found")

    # Update Student
elif choice == "4":

        roll = int(input("Enter Roll Number to Update: "))

        found = False

        for student in students:

            if student["roll"] == roll:

                student["name"] = input("Enter New Name: ")

                marks = []

                for i in range(3):
                    mark = int(input("Enter New Subject Marks: "))
                    marks.append(mark)

                student["marks"] = marks

                print("Student Updated Successfully")

                found = True
                break

        if not found:
            print("Student Not Found")

    # Delete Student
elif choice == "5":

        roll = int(input("Enter Roll Number to Delete: "))

        found = False

        for student in students:

            if student["roll"] == roll:

                students.remove(student)

                print("Student Deleted Successfully")

                found = True
                break

        if not found:
            print("Student Not Found")

    # Calculate Marks
elif choice == "6":

        if len(students) == 0:
            print("No Student Records Found")

        else:

            print("\n----- Marks Details -----")

            for student in students:

                total = sum(student["marks"])
                average = total / len(student["marks"])

                print("\nName:", student["name"])
                print("Total Marks:", total)
                print("Average Marks:", average)

                if any(mark < 35 for mark in student["marks"]):
                    print("Result: FAIL")
                else:
                    print("Result: PASS")

    # Exit
elif choice == "7":

        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again")
