#Count vowels and consonants in a string.
name = input("Enter a string: ")

vowels = 0
consonants = 0

for ch in name.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)