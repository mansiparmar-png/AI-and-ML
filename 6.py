# # Modify list vs tuple/string;
# #  compare assignment and copy();
# #   demonstrate nested shallow-copy behavior.

#   #Modify List (Mutable)
# numbers = []

# n = int(input("Enter number of elements: "))

# for i in range(n):
#     value = int(input("Enter value: "))
#     numbers.append(value)

# print("Original List:", numbers)

# index = int(input("Enter index to modify: "))
# new_value = int(input("Enter new value: "))

# numbers[index] = new_value

# print("Modified List:", numbers)

# #Modify Tuple (Immutable)
# # Dynamic Tuple

# values = []

# n = int(input("Enter number of elements: "))

# for i in range(n):
#     value = int(input("Enter value: "))
#     values.append(value)

# numbers = tuple(values)

# print("Original Tuple:", numbers)

# index = int(input("Enter index to modify: "))
# new_value = int(input("Enter new value: "))

# temp = list(numbers)

# temp[index] = new_value

# numbers = tuple(temp)

# print("Modified Tuple:", numbers)


# #Modify String (Immutable)

# # Dynamic String

# text = input("Enter a String: ")

# print("Original String:", text)

# index = int(input("Enter index to modify: "))
# new_char = input("Enter new character: ")

# if 0 <= index < len(text) and len(new_char) == 1:

#     text = text[:index] + new_char + text[index+1:]

#     print("Modified String:", text)

# else:
#     print("Invalid Index or Character")

