"""
In this program, we are implementing below 2 methods

3. write method to store employee details inside INSTANCE OBJECT
    -- Inside this method, we need a access to INSTANCE OBJECT

4. write method to get employee details from INSTANCE OBJECT
    -- Inside this method, we need a access to INSTANCE OBJECT
"""

print("Existing class 'EmployeeClass1'")
print("-"*20)
# ---------------

class EmployeeClass1:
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

print("Extending  'EmployeeClass1' and creating  'EmployeeClass2")
print("-"*20)
# ---------------
#  'EmployeeClass1 is super class/parent class
#  'EmployeeClass2 is sub class/child class
class EmployeeClass2(EmployeeClass1):
    # 3. write method to store employee details inside INSTANCE OBJECT
    #     -- Inside this method, we need a access to INSTANCE OBJECT
    def store_employee_details(self, name, email, phone=None):
        self.name = name
        self.email = email
        self.phone = phone

    # 4. write method to get employee details from INSTANCE OBJECT
    #     -- Inside this method, we need a access to INSTANCE OBJECT
    def get_employee_details(self):
        employee_details = {"name":self.name, "email":self.email, "phone":self.phone}
        return employee_details

print("#"*40, end="\n\n")
###########################

print("Store and Get company details")
print("-"*20)
# ---------------

EmployeeClass2.store_company_details("XYZ Company", "XYZ Location")
# Internally, object 'EmployeeClass2' will be passed to 1st argument 'cls'

company_details = EmployeeClass2.get_company_details()
# Internally, object 'Employee' will be passed to 1st argument 'cls'
print("company_details:", company_details)

print("#"*40, end="\n\n")
###########################

print("Create 2 objects to store 2 employee details")
print("-"*20)
# ---------------

e1 = EmployeeClass2()
e2 = EmployeeClass2()

print("#"*40, end="\n\n")
###########################


print("Store and Get DATA inside each object")
print("-"*20)
# ---------------

e1.store_employee_details("emp-1", "emp-1@email")
# Internally, object 'e1' will be passed to 'self'
e2.store_employee_details("emp-2", "emp-2@email", 12345)
# Internally, object 'e2' will be passed to 'self'


print("Employee1 Details:", e1.get_employee_details())
# Internally, object 'e1' will be passed to 'self'
print("Employee2 Details:", e2.get_employee_details())
# Internally, object 'e2' will be passed to 'self'

print("#"*40, end="\n\n")
###########################
