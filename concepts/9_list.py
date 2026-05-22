"""
list:
        - There is a option to store MULTIPLE values like list of employee names
        - We can store DUPLICATE values
        - Automatically, index number will be assigned to each and every value
"""

print("list PART-1")
print("How to store MULTIPLE values like list of employee names")
print("-"*20)
# ---------------

my_list = [10, 12.5, "Java", "Python", ("online", "offline")]
print("my_list", my_list, end="\n\n")

print("#"*40, end="\n\n")
###########################

# ---------------
# Indexing
# ---------------
# - indexing is similar to string, so all 4 options will work here as
#   well
###########################

print("list PART-2")
print("Access individual values")
print("-"*20)
# ---------------

my_list = [10, 12.5, "Java", "Python", ("online", "offline")]
print("my_list", my_list, end="\n\n")

print("0th Value:", my_list[0], end="\n\n")

print("1st Value:", my_list[1], end="\n\n")

print("2nd Value:", my_list[2]) # Java
print("3rd character in 2nd Value:", my_list[2][2], end="\n\n") # v

print("4th Value:", my_list[4]) # Using positive index number
print("4th Value:", my_list[-1]) # Using negative index number
#  ("online", "offline")
print("1st mode in 4th Value:", my_list[-1][0]) # "online"
print("3rd character in 1st mode in 4th Value:", my_list[-1][0][2]) # "l"

print("#"*40, end="\n\n")
###########################

print("list PART-3")
print("METHODS present inside 'list' class")
print("-"*20)
# ---------------

print(dir(list), end="\n\n")
# OR
print(dir(my_list))

print("#"*40, end="\n\n")
###########################

print("list PART-4")
print("count() and index() methods")
print("-"*20)
# ---------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-1", "emp-4", "emp-1"]
print("my_list", my_list, end="\n\n")

count_of_emp1 = my_list.count("emp-1")
print("count_of_emp1", count_of_emp1, end="\n\n") # 3

index_of_emp1 = my_list.index("emp-1") # 0
print("index_of_emp1", index_of_emp1, end="\n\n")

print("#"*40, end="\n\n")
###########################

print("list PART-5")
print("Add/Remove/Update")
print("-"*20)
# ---------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4"]
print("my_list", my_list, end="\n\n")

# Add
my_list.append("emp-5")
print("my_list after adding emp-5", my_list, end="\n\n")

# Update
my_list[1] = "emp-200"
print("my_list after updating emp-2 to emp-200", my_list, end="\n\n")

# Remove emp-3
my_list.pop(2)
print("my_list after removing emp-3", my_list, end="\n\n")

print("#"*40, end="\n\n")
###########################
