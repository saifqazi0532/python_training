"""
while loop: We can provide the condition and till that condition true
we can run the loop
"""

print("while loop example:")
print("-"*20)
# ---------------

x = 0
while x < 5:
    print("line-1: Value of x is:", x)
    print("line-2: Value of x is:", x)
    print("line-3: Value of x is:", x, end="\n\n")
    x = x + 1

print("#"*40, end="\n\n")
###########################
print("'break-statement:' we can MANUALLY end while-loop using break statement")
print("-"*20)
# ---------------
my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list:",my_list, end=" \n\n")

# Manually end while-loop if value is 'emp-3'
index_no = 0
while index_no < len(my_list):
    i = my_list[index_no]
    index_no = index_no + 1
    print("line-1: Value of i is:", i)
    print("line-2: Value of i is:", i)
    print("line-3: Value of i is:", i, end=" \n\n")
    if i == "emp-3":
        print("Got value emp-3, so manually ending for-loop using break statement", end=" \n\n")
        break

# Using for-loop

# Manually end for-loop if value is 'emp-3'
# for i in my_list:
#     print("line-1: Value of i is:", i)
#     print("line-2: Value of i is:", i)
#     print("line-3: Value of i is:", i, end=" \n\n")
#     if i == "emp-3":
#         print("Got value emp-3, so manually ending for-loop using break statement", end=" \n\n")
#         break

print("#"*40, end="\n\n")
###########################
print("'continue-statement': we can skip current iteration and send it for next iteration")
print("-"*20)
# ---------------
my_list = ["emp-1", "emp-3", "emp-2", "emp-3", "emp-4", "emp-3",  "emp-5"]
print("my_list:",my_list, end=" \n\n")

# skip iteration if value is emp-3
index_no = 0
while index_no < len(my_list):
    i = my_list[index_no]
    index_no = index_no + 1
    if i == "emp-3":
        print("Got value emp-3, so skipping current iteration and sending it for next iteration", end=" \n\n")
        continue
    print("line-1: Value of i is:", i)
    print("line-2: Value of i is:", i)
    print("line-3: Value of i is:", i, end=" \n\n")

# Using for-loop

# skip iteration if value is emp-3
# for i in my_list:
#     if i == "emp-3":
#         print("Got value emp-3, so skipping current iteration and sending it for next iteration", end=" \n\n")
#         continue
#     print("line-1: Value of i is:", i)
#     print("line-2: Value of i is:", i)
#     print("line-3: Value of i is:", i, end=" \n\n")

print("#"*40, end="\n\n")
###########################