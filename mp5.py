###############################Word Frequency Counter#############################33

#Accept paragraph; normalize case; count word frequency; show unique and most frequent words.

paragraph = input("Enter a paragraph: ")

# Normalize case
paragraph = paragraph.lower()

# Split paragraph into words
words = paragraph.split()

# Create dynamic dictionary
frequency = {}

# Count word frequency
for word in words:
    word = word.strip(".,!?;:")
    if word != "":
        frequency[word] = frequency.get(word, 0) + 1

# Display word frequency
print("\nWord Frequency:")
for word, count in frequency.items():
    print(word, ":", count)

# Display unique words
print("\nUnique Words:")
for word in frequency:
    if frequency[word] == 1:
        print(word)

# Find most frequent word
if frequency:
    most_frequent = max(frequency, key=frequency.get)
    print("\nMost Frequent Word:", most_frequent)
    print("Frequency:", frequency[most_frequent])
