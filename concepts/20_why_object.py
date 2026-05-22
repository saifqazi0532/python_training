"""
Why Object?

In this section, 2 terminologies
1. Encapsulation: Keeping DATA and METHODS together
2. Abstraction:
        Why we are writing methods inside the class?
        - End user of the class just need to know
        what each method is doing and no need to know
        how to implement OR how each method implemented.
        other way to say, we are defining the methods to
        provide abstraction.
"""

print("METHODS defined inside 'str' class")
print("-"*20)
# ---------------

print(dir(str))

print("#"*40, end="\n\n")
###########################

print("Create object_1 and store values")
print("-"*20)
# ---------------

object_1 = "Hi"
# Internally, it will create object of 'str' class
# and store the value "Hi" inside that object

print("#"*40, end="\n\n")
###########################

print("Create object_2 and store values")
print("-"*20)
# ---------------

object_2 = "Hello"
# Internally, it will create object of 'str' class
# and store the value "Hello" inside that object

print("#"*40, end="\n\n")
###########################

print("DATA present inside object_1")
print("-"*20)
# ---------------

print(object_1)

print("#"*40, end="\n\n")
###########################

print("DATA present inside object_2")
print("-"*20)
# ---------------

print(object_2)

print("#"*40, end="\n\n")
###########################

print("One copy of the 'str' class methods  present inside object_1")
print("-"*20)
# ---------------

print(dir(object_1))

print("#"*40, end="\n\n")
###########################

print("One copy of the 'str' class methods  present inside object_2")
print("-"*20)
# ---------------

print(dir(object_2))

print("#"*40, end="\n\n")
###########################
