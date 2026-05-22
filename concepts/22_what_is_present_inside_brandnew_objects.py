"""
What is present inside new objects?
"""
print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    pass

print("#"*40, end="\n\n")
###########################

print("Create 2 objects")
print("-"*20)
# ---------------

e1 = Employee()
# It will create new object in one memory location and name it as e1
e2 = Employee()
# It will create new object in one memory location and name it as e2

print("#"*40, end="\n\n")
###########################

print("METHODS present inside each brand new objects")
print("-"*20)
# ---------------

print("METHODS present inside class object 'Employee':", dir(Employee), sep="\n", end="\n\n")
print("METHODS present inside instance object 'e1':", dir(e1), sep="\n", end="\n\n")
print("METHODS present inside instance object 'e2':", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################

# ---------------
# About 1st class in python 'object' class
# ---------------
# - Inside 'object' class, we have some basic methods
#   which is required for each and every class
#   Example:
#   __new__() : Constructor
#   __init__() : Initializer
#
# - By default, internally, whatever there in 'object' class
#   will come to each and every class in python including
#   builtin classes, user defined classes and all the classes
#   - This is called INHERITANCE
#
# - When we create object, internally 2 methods will execute
#   1st __new__() will execute which will construct the object
#   then __init__() will execute to initialize the object
###########################
