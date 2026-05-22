"""
2 Cases
Case-1: How to access values outside the function
    - Called functions with return values
Case-2: How to pass values to variables present inside the function
    - Called functions with arguments

In this section, we will discuss
Case-1: How to access values outside the function
    - Called functions with return values
"""

"""
We need to follow 2 steps to access values outside the function
Step-1: Inside function, use 'return-statement' to specify list of values to send
Step-2: Outside function, while calling the function, assign function call
to some variable so that return value will be stored on that variable.
"""
print("Functions with SINGLE return value")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company, end=" \n")
    # Step-1: Inside function, use 'return-statement' to specify list of values to send
    return name

# Step-2: Outside function, while calling the function, assign function call
# to some variable so that return value will be stored on that variable.
received_value = employee()
print("received_value:", received_value)

print("#"*40, end="\n\n")
###########################

print("Functions with returning MULTIPLE values: TUPLE")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company, end=" \n")
    # Step-1: Inside function, use 'return-statement' to specify list of values to send
    return (name, company)

# Step-2: Outside function, while calling the function, assign function call
# to some variable so that return value will be stored on that variable.
received_value = employee()
print("received_value:", received_value)

print("#"*40, end="\n\n")
###########################

print("Functions with returning MULTIPLE values: Dictionary")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company, end=" \n")
    # Step-1: Inside function, use 'return-statement' to specify list of values to send
    return {"name": name, "company": company}

# Step-2: Outside function, while calling the function, assign function call
# to some variable so that return value will be stored on that variable.
received_value = employee()
print("received_value:", received_value)

print("#"*40, end="\n\n")
###########################
