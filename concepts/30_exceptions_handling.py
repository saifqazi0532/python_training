"""
Exceptions Handling: When we run the program, if any line is throwing error
then program will terminate on that line only. It is terminating abruptly.
This we can handle using exceptions handling.
"""
# print("WITHOUT handling exceptions")
# print("-"*20)
# # ---------------
#
# a = 10
# b = 0
# c = a/b
# print("Value of c:",c)
#
# print("#"*40, end="\n\n")
# ###########################

print("For handling exceptions, we got 4 blocks")
print("1) try-block 2) except-block 3) else-block 4) finally-block")
print("In this example, we will discuss 1) try-block 2) except-block")
print("-"*20)
# ---------------

try:
    pass
    # Keep all your code here
    # If any error comes in this block, then it will execute except-block
    # If NO error comes in this block, then it will skip except-block
except:
    pass
    # Here write logic/code to take care of the error occurred in try-block

print("#"*40, end="\n\n")
###########################
print("Handling Exceptions with example")
print("-"*20)
# ---------------

try:
    a = 10
    b = 0
    result = a / b # It will not terminate here, instead it will send to except-block
    print(result)
except:
    print("Reached except block. Got Error in try-block")

print("#"*40, end="\n\n")
###########################
# ---------------
# How exceptions handling works?
# ---------------
# - if we want to handle exceptions using try-except block
#   then we need have exception class for that error
#
# - if we don't have exception class for any error then
#   we CAN'T handle using try-except block. program
#   will terminate abruptly even though code is present
#  inside try-block
#
# - Few exception classes are present in builtins
#
# - default 'except' block know all builtin exception classes,
#   and it can handle all those types of error.
#
# - above block is throwing ZeroDivisionError, for that
#   we have class in builtin, so except block will
#   be able to accept/allow/handle.
#
# - While using any libraries, most of the libraries
#   will provide exception classes to handle
#   exceptions hapeening using library
#
# - For remaining type of error, we need to
#   write exception class
#
# - 'Exception' class is super class for all exception classes
#
# - We can specify, class name in except block
###########################

print("Handling Exceptions with class names")
print("-"*20)
# ---------------

try:
    my_list = ["Java", "Python"]
    print("100th course is:", my_list[100]) # IndexError
    a = 10
    b = 0
    result = a / b # It will not terminate here, instead it will send to except-block
    print(result)
except ZeroDivisionError: # This is 1-way to specify class name
    print("This is ZDE block")
except NameError as ne: # This is 2-way, where we can store error messages
    print("This is NameError block")
except Exception as e:
    print("Reached default exception block and error message is:", e)

print("#"*40, end="\n\n")
###########################
print("Handling exceptions, using all 4 blocks")
print("1) try-block 2) except-block 3) else-block 4) finally-block")
print("-"*20)
# ---------------

try:
    print("Reached try block")
    print("opening file handle")
    my_file_handle = open(file=r"D:\some\wrong\path.txt", mode="w")
    print("File open success")
except Exception as e:
    print("Reached except block. Got Error in try-block: ", e)
    print("We are using this block to handle file open error like file not found, permission error etc")
else:
    print("Reached else block")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
    print("All write completed")
finally:
    print("Reached finally-block")
    try:
        print("Closing file handle")
        my_file_handle.close()
        print("File close success")
    except Exception as e:
        print("Not able to close file handle. error message is:", e)

print("#"*40, end="\n\n")
###########################

# ---------------
# About 'except' block
# ---------------
# - if any error in try-block then except-block will execute
# - if NO error in try-block then except-block will be skipped
###########################

# ---------------
# About 'else' block
# ---------------
# - if any error in try-block then else-block will be skipped
# - if NO error in try-block then else-block will execute
###########################

# ---------------
# About 'finally' block
# ---------------
# - if any error OR NO error in any of the block,
# finally-block will execute.
# - So, if any error in any block, finally-block will execute.
# - So, if NO error in any block, finally-block will execute.
#   finally block will always execute
###########################
print("user defined exception class example-1")
print("-"*20)
# ---------------

# Mandatory Step: our class should be subclass of 'Exception' class
class MyError(Exception):
    pass

x = 10
try:
    if x == 10:
        raise MyError # use raise to manually throw error including builtin exception classes
    if x > 10:
        raise MyError
    if x < 10:
        raise MyError
except MyError:
    print("Reached MyError exception block")

print("#"*40, end="\n\n")
###########################

# ---------------
# About 'MyError' exception class
# ---------------
# - 'MyError' exception class is empty class but valid exception class
# - valid exception class means, we can specify MyError class name
#   in 'except' block, 'except' block can understancd MyError class
#   and 'except' block can accept/allow 'MyError exceptions
###########################

print("user defined exception class example-2")
print("-"*20)
# ---------------

# Requirement: send some message while raising exception

class MyError(Exception):
    def __init__(self, value):
        self.error_message = value

x = 10
try:
    if x == 10:
        raise MyError("Here value of x is equal to 10, so raising MyError exception")
    if x > 10:
        raise MyError("Here value of x is greater than 10, so raising MyError exception")
    if x < 10:
        raise MyError("Here value of x is less than 10, so raising MyError exception")
except MyError as me:
    print("Reached MyError exception block and error message is:", me.error_message)

print("#"*40, end="\n\n")
###########################
