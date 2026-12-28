#########################Shopping Cart#################################33

#Add/remove/update products and quantities; calculate item totals and cart total; print summary

# Shopping Cart Management System

cart = []

while True:

    print("\n===== SHOPPING CART SYSTEM =====")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. Update Product")
    print("4. View Cart")
    print("5. Calculate Cart Total")
    print("6. Print Bill")
    print("7. Exit")

    choice = input("\nEnter Your Choice: ")

    # Add Product
    if choice == "1":

        name = input("Enter Product Name: ").strip()

        found = False

        for product in cart:
            if product["name"].lower() == name.lower():
                found = True
                break

        if found:
            print("Product Already Exists!")

        else:
            price = float(input("Enter Product Price: "))
            quantity = int(input("Enter Quantity: "))

            if price < 0 or quantity <= 0:
                print("Invalid Price or Quantity!")

            else:
                product = {
                    "name": name,
                    "price": price,
                    "quantity": quantity
                }

                cart.append(product)

                print("Product Added Successfully!")

    # Remove Product
    elif choice == "2":

        name = input("Enter Product Name to Remove: ")

        found = False

        for product in cart:

            if product["name"].lower() == name.lower():

                cart.remove(product)

                print("Product Removed Successfully!")

                found = True
                break

        if not found:
            print("Product Not Found!")

    # Update Product
    elif choice == "3":

        name = input("Enter Product Name to Update: ")

        found = False

        for product in cart:

            if product["name"].lower() == name.lower():

                price = float(input("Enter New Price: "))
                quantity = int(input("Enter New Quantity: "))

                if price < 0 or quantity <= 0:
                    print("Invalid Price or Quantity!")

                else:
                    product["price"] = price
                    product["quantity"] = quantity

                    print("Product Updated Successfully!")

                found = True
                break

        if not found:
            print("Product Not Found!")

    # View Cart
    elif choice == "4":

        if len(cart) == 0:
            print("Cart is Empty!")

        else:
            print("\n===== CART DETAILS =====")

            for product in cart:

                total = product["price"] * product["quantity"]

                print("\nProduct Name:", product["name"])
                print("Price:", product["price"])
                print("Quantity:", product["quantity"])
                print("Item Total:", total)

    # Calculate Cart Total
    elif choice == "5":

        if len(cart) == 0:
            print("Cart is Empty!")

        else:
            cart_total = 0

            for product in cart:

                total = product["price"] * product["quantity"]

                cart_total += total

            print("\nCart Total:", cart_total)

    # Print Bill
    elif choice == "6":

        if len(cart) == 0:
            print("Cart is Empty!")

        else:
            print("\n========== SHOPPING BILL ==========")

            cart_total = 0

            for product in cart:

                total = product["price"] * product["quantity"]

                print("\nProduct:", product["name"])
                print("Price:", product["price"])
                print("Quantity:", product["quantity"])
                print("Total:", total)

                cart_total += total

            print("\n-----------------------------------")
            print("Grand Total:", cart_total)
            print("===================================")

    # Exit
    elif choice == "7":

        print("Thank You for Shopping!")
        break

    else:
        print("Invalid Choice! Try Again.")
