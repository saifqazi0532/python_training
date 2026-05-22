"""
How to create objects?
- using 'class' we can create n number of objects

In this section, 2 terminologies
1. CLASS OBJECT
2. INSTANCE OBJECT
"""

print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    pass

print("#"*40, end="\n\n")
###########################

# ---------------
# About 'pass' keyword
# ---------------
# - 'pass' keyword is dummy keyword
# - dummy keyword means, if we execute nothing will happen
# - use 'pass' keyword to keep any block empty like if-block, for-block
###########################

# ---------------
# About empty class 'Employee'
# ---------------
# - Even though 'Employee' class empty class,
#   it is valid class
# - valid class means
#   - we can create objects using this class
#   - we can store data inside each object
#   - Since it is empty class, inside the objects NO METHODS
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

# ---------------
# Total 3 objects
# ---------------
# CLASS OBJECT: in the name of class 'Employee', one object is
#   automatically created. We can also use this object to
#   store DATA and METHODS. We usually use this object
#   to store DATA which common for all INSTANCE objects
#
# INSTANCE OBJECT: e1 & e2, which we created.
###########################
