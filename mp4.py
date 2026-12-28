##########################################Employee Records##################################

#Store employee ID, name, department and salary; search/update; find highest-paid employee; display by department


employees = []

while True:
    print("\n----- Employee Management System -----")
    print("1. Add Employee")
    print("2. Search Employee")
    print("3. Update Employee")
    print("4. Highest Paid Employee")
    print("5. Display by Department")
    print("6. Display All Employees")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        employees.append({
            "id": emp_id,
            "name": name,
            "department": dept,
            "salary": salary
        })

        print("Employee Added Successfully!")

    elif choice == 2:
        emp_id = int(input("Enter Employee ID to Search: "))
        found = False

        for emp in employees:
            if emp["id"] == emp_id:
                print(emp)
                found = True
                break

        if not found:
            print("Employee Not Found!")

    elif choice == 3:
        emp_id = int(input("Enter Employee ID to Update: "))
        found = False

        for emp in employees:
            if emp["id"] == emp_id:
                emp["name"] = input("Enter New Name: ")
                emp["department"] = input("Enter New Department: ")
                emp["salary"] = float(input("Enter New Salary: "))
                print("Employee Updated Successfully!")
                found = True
                break

        if not found:
            print("Employee Not Found!")

    elif choice == 4:
        if employees:
            highest = max(employees, key=lambda x: x["salary"])
            print("Highest Paid Employee:")
            print(highest)
        else:
            print("No Employee Records!")

    elif choice == 5:
        department = input("Enter Department: ")
        found = False

        for emp in employees:
            if emp["department"].lower() == department.lower():
                print(emp)
                found = True

        if not found:
            print("No Employees Found in this Department!")

    elif choice == 6:
        for emp in employees:
            print(emp)

        if not employees:
            print("No Employee Records!")

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
