#Check whether a given character exists in a string.
str1 = input("Enter a string: ")
ch = input("Enter a character to search: ")

if ch in str1:
    print("Character exists in the string")
else:
    print("Character does not exist in the string")