"""
    1. Numbers:
        - There is a option to store numbers in a variable like 10, 12.5 etc
"""

print("Number Example:")
print("-"*20)
# ---------------

a = 10
# Internally,
# It will pick one memory location
# then
# it will construct object of 'int' class in that memory location
# then
# inside that object, it will store the value 10

b = 12.5
# Internally,
# It will pick one memory location
# then
# it will construct object of 'float' class in that memory location
# then
# inside that object, it will store the value 12.5


result = a + b
# Internally,
# It will pick one memory location
# then
# it will construct object of 'float' class in that memory location
# then
# inside that object, it will store the value 22.5

print("Value of a is:", a)
print("Value of b is:", b)
print("Value of result is:", result)

print("#"*40, end="\n\n")
###########################
