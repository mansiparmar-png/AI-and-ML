#Replace a particular word in a sentence.
str1 = input("Enter a sentence: ")
old = input("Enter word to replace: ")
new = input("Enter new word: ")

str2 = str1.replace(old, new)

print("Updated sentence:", str2)