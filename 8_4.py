#Check whether a string is a palindrome.
name = input("Enter a string: ")

if name == name[::-1]:
    print("Palindrome")#oyo 
else:
    print("Not Palindrome")
