#Remove duplicates; compare student groups; find common/unique values; test subset and superset


#Remove Duplicates
# numbers = [10, 20, 30, 20, 40, 10, 50]

# unique = set(numbers)

# print("Original List:", numbers)
# print("After Removing Duplicates:", unique)

#Compare Student Groups

# group1 = {1, 2, 3, 4, 5}
# group2 = {4, 5, 6, 7, 8}

# print("Group 1:", group1)
# print("Group 2:", group2)

# print("Both Groups Equal:", group1 == group2)
# print("Group 1 is Larger:", len(group1) > len(group2))

# #Find Common Values (Intersection)
# group1 = {10, 20, 30, 40}
# group2 = {30, 40, 50, 60}

# common = group1.intersection(group2)

# print("Common Values:", common)

# #Find Unique Values (Difference)

# group1 = {10, 20, 30, 40}
# group2 = {30, 40, 50, 60}

# unique = group1.difference(group2)

# print("Unique Values in Group 1:", unique)

# #Test Subset

# A = {10, 20}
# B = {10, 20, 30, 40, 50}

# print("A is Subset of B:", A.issubset(B))

# #Test Superset

A = {10, 20}
B = {10, 20, 30, 40, 50}

print("B is Superset of A:", B.issuperset(A))


