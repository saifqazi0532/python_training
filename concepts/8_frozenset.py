"""
Frozenset:
        - There is a option to store MULTIPLE values like list of employee names
        - We can store UNIQUE values
        - No index to each value
        - Unordered collection. It will NOT keep order of the values.
        order of the values will be keep changing
"""
# ---------------
# Shortcuts
# ---------------
# 1. Numbers:
#   - directly assign the value like x = 10
# 2. Strings:
#   - keep text data inside quotes like ', " , ''', """
# 3. Tuple:
#   - Keep MULTIPLE values inside ()
# 4. List:
#   - Keep MULTIPLE values inside []
# 5. Set:
#   - Keep MULTIPLE values inside {}
# 6. Dictionary:
#   - Keep MULTIPLE key & values inside {}
# 7. Frozenset:
#   - No shortcut for frozenset, so use class name to create
#   object and store values
###########################

print("frozenset PART-1")
print("How to store MULTIPLE values like list of employee names")
print("-"*20)
# ---------------

my_fs = frozenset(["emp-1", "emp-2", "emp-1", "emp-2", "emp-3"])
print(my_fs)

print("#"*40, end="\n\n")
###########################

# ---------------
# How to get index number?
# ---------------
# - frozenset will not assign index to each value
# - If we need index then we need to convert to type
#   which is having index like tuple, list etc
# example
#   my_list = list(my_fs)
###########################

print("frozenset PART-2")
print("METHODS present inside frozenset class")
print("-"*20)
# ---------------

print(dir(frozenset), end="\n\n")
# OR
print(dir(my_fs))

print("#"*40, end="\n\n")
###########################

print("frozenset PART-3")
print("union, intersection, difference methods")
print("-"*20)
# ---------------

sb_customers = frozenset(["customer-1", "customer-2", "customer-3", "customer-4"])
loan_customers = frozenset([ "customer-3", "customer-4", "customer-5", "customer-6"])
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
