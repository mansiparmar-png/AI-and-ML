
###########################Contact Book############################3

#Add, search, update, delete and list contacts; prevent duplicate names.

# Contact Management System

contacts = []

while True:

    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. List All Contacts")
    print("6. Exit")

    choice = input("\nEnter Your Choice: ")

    # Add Contact
    if choice == "1":

        name = input("Enter Name: ").strip()

        found = False

        for contact in contacts:
            if contact["name"].lower() == name.lower():
                found = True
                break

        if found:
            print("Name Already Exists!")

        else:
            phone = input("Enter Phone Number: ")
            email = input("Enter Email: ")

            contact = {
                "name": name,
                "phone": phone,
                "email": email
            }

            contacts.append(contact)

            print("Contact Added Successfully!")

    # Search Contact
    elif choice == "2":

        name = input("Enter Name to Search: ").strip()

        found = False

        for contact in contacts:

            if contact["name"].lower() == name.lower():

                print("\nContact Found!")
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])

                found = True
                break

        if not found:
            print("Contact Not Found!")

    # Update Contact
    elif choice == "3":

        name = input("Enter Name to Update: ").strip()

        found = False

        for contact in contacts:

            if contact["name"].lower() == name.lower():

                new_name = input("Enter New Name: ").strip()

                duplicate = False

                for c in contacts:
                    if c["name"].lower() == new_name.lower() and c != contact:
                        duplicate = True
                        break

                if duplicate:
                    print("Name Already Exists!")

                else:
                    contact["name"] = new_name
                    contact["phone"] = input("Enter New Phone: ")
                    contact["email"] = input("Enter New Email: ")

                    print("Contact Updated Successfully!")

                found = True
                break

        if not found:
            print("Contact Not Found!")

    # Delete Contact
    elif choice == "4":

        name = input("Enter Name to Delete: ").strip()

        found = False

        for contact in contacts:

            if contact["name"].lower() == name.lower():

                contacts.remove(contact)

                print("Contact Deleted Successfully!")

                found = True
                break

        if not found:
            print("Contact Not Found!")

    # List All Contacts
    elif choice == "5":

        if len(contacts) == 0:
            print("No Contacts Found!")

        else:

            print("\n===== CONTACT LIST =====")

            for contact in contacts:

                print("\n----------------------")
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])

            print("\nTotal Contacts:", len(contacts))

    # Exit
    elif choice == "6":

        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
