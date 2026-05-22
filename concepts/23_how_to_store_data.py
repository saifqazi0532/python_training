"""
How to store data inside object

2 ways we can store data inside object
1-way: without using methods, we can store data inside object
2-way: Using methods, we can store data inside object

In this section, we are discussing
1-way: without using methods, we can store data inside object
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

print("Store DATA inside each objects")
print("-"*20)
# ---------------

Employee.company_name = "XYZ Company"
# Internally, it will create variable 'company_name' inside the object 'Employee' and store the value
Employee.company_location = "XYZ Location"
# Internally, it will create variable 'company_location' inside the object 'Employee' and store the value
# So, inside 'Employee' object, we have 2 variables

e1.name = "emp-1"
e1.email = "emp-1@email"
# inside e1 object, we have 2 variables

e2.name = "emp-2"
e2.email = "emp-2@email"
e2.phone = 12345
# inside e2 object, we have 3 variables

print("#"*40, end="\n\n")
###########################

print("GET DATA present inside each objects")
print("-"*20)
# ---------------

print("Company Name:", Employee.company_name)
print("Company Location:", Employee.company_location, end="\n\n")

print("Employee 1 Name:", e1.name)
print("Employee 1 Email:", e1.email, end="\n\n")

print("Employee 2 Name:", e2.name)
print("Employee 2 Email:", e2.email)
print("Employee 2 Phone:", e2.phone, end="\n\n")

print("#"*40, end="\n\n")
###########################