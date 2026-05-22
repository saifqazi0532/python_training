"""
About __ double underscore names:
- Few  __ double underscore names are used by 'object' class like
    __new__(): Constructor
    __init__(): Initializer

- Few  __ double underscore names are given to all the operators like +, - etc
    Example:
        + = __add__
        - = __sub__

- Few  __ double underscore names are given some functions
    like __len__() is for len() builtin function

We can find complete list of __ names here
https://docs.python.org/3/reference/datamodel.html#special-method-names
"""
print("Supported __init__() method to initialize the object")
print("-"*20)
# ---------------

# We are overriding __init__() method which coming from object class
# We can use same name as super class method names: POLYMORPHISM
class Employee:
    def __init__(self, name):
        self.name = name
    def get_name(self):
        return self.name

e1 = Employee("emp-1")
e2 = Employee("emp-2")

print("Employee 1 Name:", e1.get_name())
print("Employee 2 Name:", e2.get_name())

print("#"*40, end="\n\n")
###########################
print("Supporting +")
print("-" * 20)
# ---------------

class Employee:
    def __init__(self, name):
        self.name = name
    def get_name(self):
        return self.name
    def __add__(self, second_object): # self=e1, second_object=e2
        concat_names = self.name + second_object.name
        return concat_names

e1 = Employee("emp-1")
e2 = Employee("emp-2")

print("Employee 1 Name:", e1.get_name())
print("Employee 2 Name:", e2.get_name(), end="\n\n")

concat_result = e1 + e2 # + is internally mapped to __add__
print("concat_result:", concat_result, end="\n\n")

print("#" * 40, end="\n\n")
###########################
print("Supporting len() function")
print("-" * 20)
# ---------------

class Employee:
    def __init__(self, name):
        self.name = name
    def get_name(self):
        return self.name
    def __add__(self, second_object): # self=e1, second_object=e2
        concat_names = self.name + second_object.name
        return concat_names
    def __len__(self):
        return len(self.name)

e1 = Employee("emp-1")
e2 = Employee("emp-20")

print("Employee 1 Name:", e1.get_name())
print("Employee 2 Name:", e2.get_name(), end="\n\n")

concat_result = e1 + e2 # + is internally mapped to __add__
print("concat_result:", concat_result, end="\n\n")

print("Employee 1 Name length:", len(e1)) # len() is internally mapped to __len__
print("Employee 2 Name length:", len(e2), end="\n\n")

print("#" * 40, end="\n\n")
###########################
