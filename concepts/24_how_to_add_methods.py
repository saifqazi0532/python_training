"""
How to add methods:
which covers "2-way: Using methods, we can store data inside object"
which is specified in previous program
"""
"""
Requirement:
1. write method to store company details inside CLASS OBJECT
2. write method to get company details from  CLASS OBJECT
3. write method to store employee details inside INSTANCE OBJECT
4. write method to get employee details from INSTANCE OBJECT
5. write method to get employee name from INSTANCE OBJECT,
    and convert employee name to uppercase and return.
6. write method to get company details from CLASS OBJECT
    and write to json file
7. write method to get company details from  json file
"""

"""
We need to decide, which object access we need inside each method

1. write method to store company details inside CLASS OBJECT
    -- Inside this method, we need a access to CLASS OBJECT

2. write method to get company details from  CLASS OBJECT
    -- Inside this method, we need a access to CLASS OBJECT

3. write method to store employee details inside INSTANCE OBJECT
    -- Inside this method, we need a access to INSTANCE OBJECT

4. write method to get employee details from INSTANCE OBJECT
    -- Inside this method, we need a access to INSTANCE OBJECT

5. write method to get employee name from INSTANCE OBJECT,
    and convert employee name to uppercase and return.
    -- Inside this method, we need a access to INSTANCE OBJECT

6. write method to get company details from CLASS OBJECT
    and write to json file
    -- Inside this method, we need a access to CLASS OBJECT

7. write method to get company details from  json file
    -- Inside this method, we DON'T need any object
        ---  Inside this method, we DON'T need CLASS object
        --- Inside this method, we DON'T need INSTANCE object
"""
"""
We will implement below 2 methods in this program.

1. write method to store company details inside CLASS OBJECT
    -- Inside this method, we need a access to CLASS OBJECT

2. write method to get company details from  CLASS OBJECT
    -- Inside this method, we need a access to CLASS OBJECT
"""

print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    # 1. write method to store company details inside CLASS OBJECT
    #     -- Inside this method, we need a access to CLASS OBJECT
    @classmethod
    def store_company_details(cls, company_name, company_location):
        cls.company_name = company_name
        cls.company_location = company_location

    # 2. write method to get company details from  CLASS OBJECT
    #     -- Inside this method, we need a access to CLASS OBJECT
    @classmethod
    def get_company_details(cls):
        company_details = {"company_name":cls.company_name, "company_location":cls.company_location}
        return company_details

print("#"*40, end="\n\n")
###########################

print("Store and Get company details")
print("-"*20)
# ---------------

Employee.store_company_details("XYZ Company", "XYZ Location")
# Internally, object 'Employee' will be passed to 1st argument 'cls'

company_details = Employee.get_company_details()
# Internally, object 'Employee' will be passed to 1st argument 'cls'
print("company_details:", company_details)

# - @classmethod is decorator, it is another type of function
# - @classmethod will take care of passing class-object to 'cls'
#   even though if you call using instance-object.
print("#"*40, end="\n\n")
###########################
