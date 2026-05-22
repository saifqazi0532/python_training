"""
set:
        - There is a option to store MULTIPLE values like list of employee names
        - We can store UNIQUE values
        - No index to each value
        - Unordered collection. It will NOT keep order of the values.
        order of the values will be keep changing
"""

print("set PART-1")
print("How to store MULTIPLE values like list of employee names")
print("-"*20)
# ---------------

my_set = {"emp-1", "emp-2", "emp-1", "emp-2", "emp-3"}
print(my_set)
# OR
my_set = set(["emp-1", "emp-2", "emp-1", "emp-2", "emp-3"])
print(my_set)

print("#"*40, end="\n\n")
###########################

# ---------------
# How to get index number?
# ---------------
# - set will not assign index to each value
# - If we need index then we need to convert to type
#   which is having index like tuple, list etc
# example
#   my_list = list(my_set)
###########################

print("set PART-2")
print("METHODS present inside set class")
print("-"*20)
# ---------------

print(dir(set), end="\n\n")
# OR
print(dir(my_set))

print("#"*40, end="\n\n")
###########################

print("set PART-3")
print("union, intersection, difference methods")
print("-"*20)
# ---------------

sb_customers = set(["customer-1", "customer-2", "customer-3", "customer-4"])
loan_customers = set([ "customer-3", "customer-4", "customer-5", "customer-6"])
print("sb_customers:", sb_customers)
print("loan_customers:", loan_customers, end="\n\n")

total_customers = sb_customers.union(loan_customers)
print("total_customers:", total_customers, end="\n\n")

customers_having_both = sb_customers.intersection(loan_customers)
print("customers_having_both:", customers_having_both, end="\n\n")

customers_not_having_loan = sb_customers.difference(loan_customers)
print("customers_not_having_loan:", customers_not_having_loan)

print("#"*40, end="\n\n")
###########################

print("set PART-4")
print("Add/Remove/Update")
print("-"*20)
# ---------------

sb_customers = {"customer-1", "customer-2", "customer-3", "customer-4"}
loan_customers = {"customer-3", "customer-4", "customer-5", "customer-6"}
print("sb_customers:", sb_customers)
print("loan_customers:", loan_customers, end="\n\n")

# Add
sb_customers.add("customer-50")
print("sb_customers after adding customer-50:", sb_customers, end="\n\n")

# Remove
sb_customers.remove("customer-2")
print("sb_customers after removing customer-2:", sb_customers, end="\n\n")

# Update
sb_customers.update(loan_customers)
print("sb_customers after updating loan_customers:", sb_customers, end="\n\n")

print("#"*40, end="\n\n")
###########################
