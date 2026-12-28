#Create a simple bill generator accepting product name, quantity and price.
name = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price: "))

total = quantity * price

print("\n----- BILL -----")
print("Product Name:", name)
print("Quantity:", quantity)
print("Price:", price)
print("Total Amount:", total)