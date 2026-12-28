
name = input("Enter Name: ")
units = int(input("Enter Units: "))

if units > 0 and units <= 100:
    bill = units * 2
elif units >=101 and units <=200:
    bill = 100 * 2 + (units - 100) * 3 
elif units >= 201 and units <= 300:
    bill = 100 * 2 + 100 * 3 + (units - 200) * 5
else:
      
    bill = 100 * 2 + 100 * 3 + 100 * 5 + (units - 300) * 7
total = bill + 80
print("Name:", name)
print("Total Units:", units)
print("Electricity Bill:", bill)
print("Meter Charge:", 80)
print("Total Bill:", total)
