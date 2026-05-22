"""
Strings:
        - There is a option yo store text data in a variable
            like name, email-id, address, word, sentence, paragraph etc.
        - Automatically, index number will be assigned to each and every character
"""
print("Strings PART-1")
print("How to store text data like name, email, word, sentence, paragraph etc.")
print("-"*20)
# ---------------

a = 'PERSON'
b = "PERSON'S"
c = """PERSON'S HEIGHT IS XYZ" (" represents inch)"""
d ='''PERSON'S HEIGHT IS XYZ" (" represents inch)'''
e = 'PERSON\'S'

print(a, b, c, d, e) # default sep="One-SPACE". It will print each value separated by single space
print(a, b, c, d, e, sep="\n") # put \n between each value

print("#"*40, end="\n\n")
###########################

print("Strings PART-2")
print("How to store text data like name, email, word, sentence, paragraph etc.")
print("-"*20)
# ---------------

my_file_path_1 = "C:\newfolder\test.py"
# Inside textdata/string, few characters with \ will be
# used for some other purpose. example
# \n is used for replacing with new line
# \t is used for replacing with tab space
print("my_file_path_1=", my_file_path_1, end="\n\n")

my_file_path_2 =r"C:\newfolder\test.py"
# r -> raw string. which means, no special meaning
# for the characters after \. so \n\t will store as it is.
print("my_file_path_2=", my_file_path_2, end="\n\n")

my_file_path_3 = repr(my_file_path_1)
# repr() will convert existing string into raw format
print("my_file_path_3=", my_file_path_3, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Strings PART-3")
print("How to store text data like name, email, word, sentence, paragraph etc.")
print("-"*20)
# ---------------
x = 10
y = 20
my_string = f"Value of x is {x} and value of y is  {y}"
# f -> format
# f -> will take care of replacing {variable_name} with value
print("my_string=", my_string, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Strings PART-4")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things,")
print("2nd thing is: We can get substring")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

# Refer examples in 6_strings.xlsx
print("sub string from index-1 to 6 using positive index number:", my_string[1:6])
print("sub string from index-1 to 6 using negative index number:", my_string[-7:-2], end="\n\n")

print("sub string from BEGINNING to index-6 using positive index number:", my_string[:6])
print("sub string from BEGINNING to index-6 using negative index number:", my_string[ :-2], end="\n\n")

print("sub string from index-1 to END using positive index number:", my_string[1:])
print("sub string from index-1 to END using negative index number:", my_string[-7:], end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Strings PART-6")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things,")
print("3rd thing is: We can skip characters")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

# Refer examples in 6_strings.xlsx
print("sub string from index-1 to 6 using positive index number with default step=1:", my_string[1:6])
print("sub string from index-1 to 6 using negative index number with default step=1::", my_string[-7:-2], end="\n\n")
# default step=1 which means, from index-1 to 6, give me every character

print("sub string from index-1 to 6 using positive index number with step=1:", my_string[1:6:1])
print("sub string from index-1 to 6 using negative index number with step=1::", my_string[-7:-2:1], end="\n\n")
# step=1 which means, from index-1 to 6, give me every character

print("sub string from index-1 to 6 using positive index number with step=2:", my_string[1:6:2])
print("sub string from index-1 to 6 using negative index number with step=2::", my_string[-7:-2:2], end="\n\n")
# step=2 which means, from index-1 to 6, give me every 2nd character

print("sub string from index-1 to 6 using positive index number with step=3:", my_string[1:6:3])
print("sub string from index-1 to 6 using negative index number with step=3::", my_string[-7:-2:3], end="\n\n")
# step=3 which means, from index-1 to 6, give me every 3rd character

print("#"*40, end="\n\n")
###########################
print("Strings PART-7")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things,")
print("4th thing is: We can traverse in reverse order")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

# Steps to traverse in reverse order
# Example: index-6 to 1 in reverse direction
# Step-1: start index should be 6
# Step-2: end index should be 1
# Step-3: step value should be negative value
# IMPORTANT: We need to STRICTLY follow all 3 steps.
# if we miss one step then we will get EMPTY string

# Refer examples in 6_strings.xlsx
print("substring from index-6 to 1 using positive index number with steps=-1:", my_string[6:1:-1])
print("substring from index-6 to 1 using negative index number with steps=-1:", my_string[-2:-7:-1], end="\n\n")
# step=-1 which means, from index 6 to 1, give me every character where
# character at start index-6 will be included in the substring and
# character at end index-1 will be excluded from the substring

print("substring from index-6 to 1 using positive index number with steps=-2:", my_string[6:1:-2])
print("substring from index-6 to 1 using negative index number with steps=-2:", my_string[-2:-7:-2], end="\n\n")
# step=-2 which means, from index 6 to 1, give me every 2nd character where
# character at start index-6 will be included in the substring and
# character at end index-1 will be excluded from the substring

print("#"*40, end="\n\n")
###########################
print("METHODS defined inside 'str' class")
print("-"*20)
# ---------------

print(dir(str))

print("#"*40, end="\n\n")
###########################

print("Create object_1 and store values")
print("-"*20)
# ---------------

object_1 = "Hi"
# Internally, it will create object of 'str' class
# and store the value "Hi" inside that object

print("#"*40, end="\n\n")
###########################

print("Create object_2 and store values")
print("-"*20)
# ---------------

object_2 = "Hello"
# Internally, it will create object of 'str' class
# and store the value "Hello" inside that object

print("#"*40, end="\n\n")
###########################

print("DATA present inside object_1")
print("-"*20)
# ---------------

print(object_1)

print("#"*40, end="\n\n")
###########################

print("DATA present inside object_2")
print("-"*20)
# ---------------

print(object_2)

print("#"*40, end="\n\n")
###########################

print("One copy of the 'str' class methods  present inside object_1")
print("-"*20)
# ---------------

print(dir(object_1))

print("#"*40, end="\n\n")
###########################

print("One copy of the 'str' class methods  present inside object_2")
print("-"*20)
# ---------------

print(dir(object_2))

print("#"*40, end="\n\n")
###########################
print("Learning upper() and lower() method")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

lower_my_string = my_string.lower()
print("lower_my_string=", lower_my_string, end="\n\n")

upper_my_string = lower_my_string.upper()
print("upper_my_string=", upper_my_string, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Learning capitalize() method")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

capitalize_my_string = my_string.capitalize()
print("capitalize_my_string=", capitalize_my_string, end="\n\n")

print("#"*40, end="\n\n")
###########################

print("Learning find() method")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

# Feature-1
index_of_1st_E = my_string.find("E") # returns index of 1st occurance of 'E'
print("index_of_1st_E=", index_of_1st_E, end="\n\n")

# Feature-2
index_of_2nd_E = my_string.find("E", 3) # start from index-3, instead of from the beginning
print("index_of_2nd_E=", index_of_2nd_E)

# Feature-3
index_of_COME = my_string.find("COME") # returns index of 'C'
print("index_of_COME=", index_of_COME)

# Feature-4
index_of_XYZ = my_string.find("XYZ")  # Returns -1 if not found
print("index_of_XYZ=", index_of_XYZ)

print("#"*40, end="\n\n")
###########################
# ---------------
# index() and find() methods difference
# ---------------
# - 1st 3 features specified in find() will work in index() as well
# - last feature, that is not found case, find() will return '-1'
#   but index() will throw IndexError
###########################

print("Learning removeprefix(), removesuffix() and startswith()  method")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

remove_prefix = my_string.removeprefix("WEL")
print("remove_prefix=", remove_prefix, end="\n\n")

remove_suffix = my_string.removesuffix("ME")
print("remove_suffix=", remove_suffix, end="\n\n")

starts_with_WEL = my_string.startswith("WEL")
print("starts_with_WEL=", starts_with_WEL, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Learning split()  method")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string=", my_string, end="\n\n")

# Feature-1
split_by_space = my_string.split() # split by space
print("split_by_space:", split_by_space)

# Feature-2
split_by_C = my_string.split("C")
print("split_by_C:", split_by_C)

print("#"*40, end="\n\n")
###########################

