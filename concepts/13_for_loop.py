"""
for-loop: Use this for iterating any collection
"""
print("Iterate string")
print("-"*20)
# ---------------

my_string = "Python"
print("my_string:",my_string, end=" \n")

for i in my_string:
    print("line-1: Value of i is:", i)
    print("line-2: Value of i is:", i)
    print("line-3: Value of i is:", i, end=" \n")

print("#"*40, end="\n\n")
###########################

print("Iterate list")
print("-"*20)
# ---------------
my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list:",my_list, end=" \n")

for i in my_list:
    print("line-1: Value of i is:", i)
    print("line-2: Value of i is:", i)
    print("line-3: Value of i is:", i, end=" \n")

print("#"*40, end="\n\n")
###########################

print("Iterate dictionary")
print("-"*20)
# ---------------

my_dictionary = {"course": "Python", "duration": 5, "mode": "online"}
print("my_dictionary:",my_dictionary, end=" \n")

for k in my_dictionary: # Iterate key
    print("Key is:", k)
    print("Value is:", my_dictionary[k])

print("#"*40, end="\n\n")
###########################
print("'break-statement:' we can MANUALLY end for-loop using break statement")
print("-"*20)
# ---------------
my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list:",my_list, end=" \n\n")

# Manually end for-loop if value is 'emp-3'
for i in my_list:
    print("line-1: Value of i is:", i)
    print("line-2: Value of i is:", i)
    print("line-3: Value of i is:", i, end=" \n\n")
    if i == "emp-3":
        print("Got value emp-3, so manually ending for-loop using break statement", end=" \n\n")
        break

print("#"*40, end="\n\n")
###########################
print("'continue-statement': we can skip current iteration and send it for next iteration")
print("-"*20)
# ---------------
my_list = ["emp-1", "emp-3", "emp-2", "emp-3", "emp-4", "emp-3",  "emp-5"]
print("my_list:",my_list, end=" \n\n")

# skip iteration if value is emp-3
for i in my_list:
    if i == "emp-3":
        print("Got value emp-3, so skipping current iteration and sending it for next iteration", end=" \n\n")
        continue
    print("line-1: Value of i is:", i)
    print("line-2: Value of i is:", i)
    print("line-3: Value of i is:", i, end=" \n\n")

print("#"*40, end="\n\n")
###########################