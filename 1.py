#Create 10 values; max/min/sum/average; even/odd; reverse; remove duplicates; sort; search; second-largest; merge and find common values
# Create a list of 10 values
numbers = []

for i in range(10):
    num = int(input("Enter number: "))
    numbers.append(num)

print("\nOriginal List:", numbers)

# Maximum and Minimum
# print("Maximum:", max(numbers))
# print("Minimum:", min(numbers))

# Sum and Average
# total = sum(numbers)
# average = total / len(numbers)

# print("Sum:", total)
# print("Average:", average)

# # Even and Odd Numbers
# even = []
# odd = []

# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# print("Even Numbers:", even)
# print("Odd Numbers:", odd)

# # Reverse List
# print("Reverse List:", numbers[::-1])

# # Remove Duplicates
# unique = list(set(numbers))
# print("Without Duplicates:", unique)

# # Sort List
# numbers.sort()
# print("Sorted List:", numbers)

# # Search an Element
# search = int(input("\nEnter number to search: "))

# if search in numbers:
#     print("Element Found")
# else:
#     print("Element Not Found")

# # Second Largest Number
# unique.sort()

# if len(unique) >= 2:
#     print("Second Largest:", unique[-2])
# else:
#     print("Second largest number not available")

# # Merge Two Lists
# list1 = [10, 20, 30]
# list2 = [30, 40, 50]

# merged = list1 + list2
# print("Merged List:", merged)

# # Find Common Values
# common = []

# for num in list1:
#     if num in list2 and num not in common:
#         common.append(num)

# print("Common Values:", common)
