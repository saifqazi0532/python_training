"""
Conditional statement 'if':
"""
print("Using only if-blocks")
print("-"*20)
# ---------------

x = 10
if (x == 10) and (x < 100):
    print("line-1: x is equal to 10")
    print("line-2: x is equal to 10")
    print("line-3: x is equal to 10")

if (x < 10):
    print("line-1: x is less than 10")
    print("line-2: x is less than 10")
    print("line-3: x is less than 10")

if (x > 10):
    print("line-1: x is greater than 10")
    print("line-2: x is greater than 10")
    print("line-3: x is greater than 10")

print("#"*40, end="\n\n")
###########################

# ---------------
# Style Guide
# ---------------
# https://peps.python.org/pep-0008/
###########################

print("Using  if- and elif blocks")
print("-"*20)
# ---------------

x = 10
if (x == 10) and (x < 100):
    print("line-1: x is equal to 10")
    print("line-2: x is equal to 10")
    print("line-3: x is equal to 10")

elif (x < 10):
    print("line-1: x is less than 10")
    print("line-2: x is less than 10")
    print("line-3: x is less than 10")

elif (x > 10):
    print("line-1: x is greater than 10")
    print("line-2: x is greater than 10")
    print("line-3: x is greater than 10")

print("#"*40, end="\n\n")
###########################

print("Using  if- and elif blocks")
print("-"*20)
# ---------------

x = 10
if (x == 10) and (x < 100):
    print("line-1: x is equal to 10")
    print("line-2: x is equal to 10")
    print("line-3: x is equal to 10")

elif (x < 10):
    print("line-1: x is less than 10")
    print("line-2: x is less than 10")
    print("line-3: x is less than 10")

else:
    print("line-1: x is greater than 10")
    print("line-2: x is greater than 10")
    print("line-3: x is greater than 10")

print("#"*40, end="\n\n")
###########################
# ---------------
# 'if' statement with collection classes
# ---------------
# - We can make use 'if' statement with collection classes for
#   2 purposes
#   1) to verify whether some values are present or not
#  2) compare 2 or more collection classes
###########################

print("'if' with strings")
print("-"*20)
# ---------------

my_string = "Python"
print("my_string:", my_string, end="\n\n")

# Verification
if "th" in my_string:
    print("Sub string 'th' found")

# Compare
if my_string == "Python":
    print("my_string is equal to 'Python'")

print("#"*40, end="\n\n")
###########################

print("'if' with list")
print("-"*20)
# ---------------

my_list_1 = ["emp-1", "emp-2", "emp-3", "emp-4"]
print("my_list_1:", my_list_1, end="\n\n")

my_list_2 = ["emp-1", "emp-2", "emp-3"]
print("my_list_2:", my_list_2, end="\n\n")

# Verify
if "emp-1" in my_list_2:
    print("Employee 'emp-1' found")

# Compare
if my_list_2 in  my_list_1:
    print("my_list_2 is subset of my_list_1")

if my_list_1 == my_list_2:
    print("both lists are equal")
else:
    print("both lists are not equal")

print("#"*40, end="\n\n")
###########################