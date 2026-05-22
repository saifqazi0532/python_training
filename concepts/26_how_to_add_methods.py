"""
In this program, we are adding below method
5. write method to get employee name from INSTANCE OBJECT,
    and convert employee name to uppercase and return.
    -- Inside this method, we need a access to INSTANCE OBJECT
"""

"""
INHERITANCE: Instead of adding methods to same class,
we are extending existing class, in new class adding above method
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

print("Extending  'EmployeeClass2' and creating  'EmployeeClass3")
print("-"*20)
# ---------------

class EmployeeClass3(EmployeeClass2):
    # 5. write method to get employee name from INSTANCE OBJECT,
    #     and convert employee name to uppercase and return.
    #     -- Inside this method, we need a access to INSTANCE OBJECT
    def convert_to_uppercase(self):
        name_upper = self.name.upper()
        email_upper = self.email.upper()
        upper_case = {"name":name_upper, "email":email_upper, "phone":self.phone}
        return upper_case

print("#"*40, end="\n\n")
###########################

print("Store and Get company details")
print("-"*20)
# ---------------

EmployeeClass3.store_company_details("XYZ Company", "XYZ Location")

company_details = EmployeeClass3.get_company_details()
print("company_details:", company_details)

print("#"*40, end="\n\n")
###########################

print("Create 2 objects to store 2 employee details")
print("-"*20)
# ---------------

e1 = EmployeeClass3()
e2 = EmployeeClass3()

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

print("Get employee details in uppercase")
print("-"*20)
# ---------------

employee_1_details = e1.convert_to_uppercase()
print("employee_1_details:", employee_1_details)

employee_2_details = e2.convert_to_uppercase()
print("employee_2_details:", employee_2_details)

print("#"*40, end="\n\n")
###########################
