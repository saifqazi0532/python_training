"""
Tuple:
        - There is a option to store MULTIPLE values like list of employee names
        - We can store DUPLICATE values
        - Automatically, index number will be assigned to each and every value
"""

print("Tuple PART-1")
print("How to store MULTIPLE values like list of employee names")
print("-"*20)
# ---------------

my_tuple = (10, 12.5, "Java", "Python", ("online", "offline"))
print("my_tuple", my_tuple, end="\n\n")

print("#"*40, end="\n\n")
###########################

# ---------------
# Indexing
# ---------------
# - indexing is similar to string, so all 4 options will work here as
#   well
###########################

print("Tuple PART-2")
print("Access individual values")
print("-"*20)
# ---------------

my_tuple = (10, 12.5, "Java", "Python", ("online", "offline"))
print("my_tuple", my_tuple, end="\n\n")

print("0th Value:", my_tuple[0], end="\n\n")

print("1st Value:", my_tuple[1], end="\n\n")

print("2nd Value:", my_tuple[2]) # Java
print("3rd character in 2nd Value:", my_tuple[2][2], end="\n\n") # v

print("4th Value:", my_tuple[4]) # Using positive index number
print("4th Value:", my_tuple[-1]) # Using negative index number
#  ("online", "offline")
print("1st mode in 4th Value:", my_tuple[-1][0]) # "online"
print("3rd character in 1st mode in 4th Value:", my_tuple[-1][0][2]) # "l"

print("#"*40, end="\n\n")
###########################
print("Tuple PART-3")
print("METHODS present inside 'tuple' class")
print("-"*20)
# ---------------

print(dir(tuple), end="\n\n")
# OR
print(dir(my_tuple))

print("#"*40, end="\n\n")
###########################

print("Tuple PART-4")
print("count() and index() methods")
print("-"*20)
# ---------------

my_tuple = ("emp-1", "emp-2", "emp-3", "emp-1", "emp-4", "emp-1")
print("my_tuple", my_tuple, end="\n\n")

count_of_emp1 = my_tuple.count("emp-1")
print("count_of_emp1", count_of_emp1, end="\n\n") # 3

index_of_emp1 = my_tuple.index("emp-1") # 0
print("index_of_emp1", index_of_emp1, end="\n\n")

print("#"*40, end="\n\n")
###########################
