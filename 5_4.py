#Calculate total and average marks of five subjects.
s1 = int(input("Enter subject 1 marks: "))
s2 = int(input("Enter subject 2 marks: "))
s3 = int(input("Enter subject 3 marks: "))
s4 = int(input("Enter subject 4 marks: "))
s5 = int(input("Enter subject 5 marks: "))

total = s1 + s2 + s3 + s4 + s5
average = total / 5

print("Total Marks =", total)
print("Average Marks =", average)