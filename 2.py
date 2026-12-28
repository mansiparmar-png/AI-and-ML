#Create/access tuples; length, max, min, count and index; concatenate; convert list to tuple and back.
# Create Tuple
# numbers = (10, 20, 30, 40, 50)

# print("Tuple:", numbers)

# # Access Elements
# print("First Element:", numbers[0])
# print("Last Element:", numbers[-1])
# print("Third Element:", numbers[2])

#min,max,length,count,index

# numbers = (10, 20, 30, 20, 40, 50, 20)

# print("Length:", len(numbers))
# print("Maximum:", max(numbers))
# print("Minimum:", min(numbers))
# print("Count of 20:", numbers.count(20))
# print("Index of 30:", numbers.index(30))

# #Concatenate Two Tuples
# tuple1 = (10, 20, 30)
# tuple2 = (40, 50, 60)

# result = tuple1 + tuple2

# print("First Tuple:", tuple1)
# print("Second Tuple:", tuple2)
# print("Merged Tuple:", result)

# #Convert List into Tuple

# my_list = [10, 20, 30, 40, 50]

# my_tuple = tuple(my_list)

# print("Original List:", my_list)
# print("Converted Tuple:", my_tuple)

# #Convert Tuple into List
my_tuple = (10, 20, 30, 40, 50)

my_list = list(my_tuple)

print("Original Tuple:", my_tuple)
print("Converted List:", my_list)

