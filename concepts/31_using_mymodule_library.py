"""
In this program, we are accessing
- all variables
- all functions
- all classes
which is present in mymodule library
"""

"""
2 ways we can access
1-way: using 'import-statement
2-way: using 'from-import-statement'
"""

print("1-way: using 'import-statement")
print("-"*20)
# ---------------

import mymodule

print("Course Name:", mymodule.course)

add_result = mymodule.my_add_function(10, 20)
print("add_result:", add_result)

e1 = mymodule.Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
###########################

print("2-way: using 'from-import-statement'")
print("-"*20)
# ---------------

from mymodule import course, my_add_function, Employee

print("Course Name:", course)

add_result = my_add_function(10, 20)
print("add_result:", add_result)

e1 = Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
###########################

print("WITH SHORT NAME: 1-way: using 'import-statement")
print("-"*20)
# ---------------

import mymodule as mm

print("Course Name:", mm.course)

add_result = mm.my_add_function(10, 20)
print("add_result:", add_result)

e1 = mm.Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
###########################

print("WITH SHORT NAME: 2-way: using 'from-import-statement'")
print("-"*20)
# ---------------

from mymodule import course as c, my_add_function as maf, Employee as E

print("Course Name:", c)

add_result = maf(10, 20)
print("add_result:", add_result)

e1 = E("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
###########################
