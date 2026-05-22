"""
In this section, we will discuss,
Case-2: How to pass values to variables present inside the function
    - Called functions with arguments
"""
"""
4 ways, we can pass values to functions
1-way: Positional Arguments
    - While calling the function, we can pass only VALUES
2-way: Keyword Arguments
    - While calling the function, we can pass both ARGUMENT NAME and VALUES
3-way: Variable Positional Arguments
    - We can pass 0 or more VALUES to SINGLE argument
4-way: Variable Keyword Arguments
    - We can pass 0 or more both ARGUMENT NAME and VALUES to SINGLE argument
"""

print("""1-way: Positional Arguments
    - While calling the function, we can pass only VALUES""")
print("-"*20)
# ---------------

# / -> is just syntax to tell it is POSITIONAL arguments
# / -> is not counted as an argument, so, below function
#       is taking only 2 arguments NOT 3

# name, company are called positional arguments
#   where we can pass only values to these 2 arguments
def employee(name, company, /):
    print("Name:", name)
    print("Company:", company, end=" \n")
    return {"name": name, "company": company}

# We can pass only values
received_value = employee("emp-1", "comp-1")
print("received_value:", received_value)

#  We can't pass both argument name and values
# So, we code will throw error
# received_value = employee(name="emp-1", company= "comp-1")
# print("received_value:", received_value)

print("#"*40, end="\n\n")
###########################


print("#"*40, end="\n\n")
###########################
print("""2-way: Keyword Arguments
    - While calling the function, we can pass both ARGUMENT NAME and VALUES""")
print("-"*20)
# ---------------

# * -> is just syntax to tell it is KEYWORD arguments
# * -> is not counted as an argument, so, below function
#       is taking only 2 arguments NOT 3

# name, company are called keyword arguments
#   where we can pass both ARGUMENT NAME and VALUE to these 2 arguments
def employee(*, name, company):
    print("Name:", name)
    print("Company:", company, end=" \n")
    return {"name": name, "company": company}

# We can't pass only values
# So, we code will throw error
# received_value = employee("emp-1", "comp-1")
# print("received_value:", received_value)

received_value = employee(name="emp-1", company= "comp-1")
print("received_value:", received_value)

print("#"*40, end="\n\n")
###########################
print("Both positional and keyword arguments passed to the function")
print("-"*20)
# ---------------

# name, company are called positional/keyword arguments
#   where we can pass only values OR we can pass BOTH argument name and value
def employee(name, company):
    print("Name:", name)
    print("Company:", company, end=" \n")
    return {"name": name, "company": company}

# We can pass only values
received_value = employee("emp-1", "comp-1")
print("received_value:", received_value)

#  We can pass both argument name and values
received_value = employee(name="emp-1", company= "comp-1")
print("received_value:", received_value)

print("""3-way: Variable Positional Arguments
    - We can pass 0 or more VALUES to SINGLE argument""")
print("-"*20)
# ---------------

def my_add_function(*a):
    print("Received all values passed to the function and keeping all values in TUPLE 'a': ", a)

my_add_function()
my_add_function(10)
my_add_function(10, 20, 30, 40)

print("#"*40, end="\n\n")
###########################
print("""3-way: Variable Positional Arguments
    - We can pass 0 or more VALUES to SINGLE argument""")
print("-"*20)
# ---------------

def my_add_function(*a):
    print("Received all values passed to the function and keeping all values in TUPLE 'a': ", a)

my_add_function()
my_add_function(10)
my_add_function(10, 20, 30, 40)

print("#"*40, end="\n\n")
###########################
print("""4-way: Variable Keyword Arguments
    - We can pass 0 or more both ARGUMENT NAME and VALUES to SINGLE argument""")
print("-"*20)
# ---------------

# **a is , variable keyword argument
def employee_profile(**a):
    print("Received all both ARGUMENT NAME and VALUES passed to the function and keeping all values in DICTIONARY 'a': ", a)

employee_profile()
employee_profile(name="emp-1", company="comp-1")
employee_profile(name="emp-2", company="comp-2", phone=12345)

print("#"*40, end="\n\n")
###########################

