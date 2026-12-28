#Compare Assignment and copy()
# Dynamic Input

numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input("Enter value: "))
    numbers.append(value)

# Assignment
new_numbers = numbers

print("Original:", numbers)
print("Assigned:", new_numbers)

new_numbers.append(100)

print("After Modification:")
print("Original:", numbers)
print("Assigned:", new_numbers)

#copy()

# Dynamic Input

numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input("Enter value: "))
    numbers.append(value)

# Copy
new_numbers = numbers.copy()

print("Original:", numbers)
print("Copied:", new_numbers)

new_numbers.append(100)

print("After Modification:")
print("Original:", numbers)
print("Copied:", new_numbers)