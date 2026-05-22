"""
Dictionary:
        - There is a option to store MULTIPLE values like list of employee names
        - We can store DUPLICATE values
        - MANUALLY we need to assign index to each value. Called KEY/VALUE
"""

print("Dictionary PART-1")
print("How to store MULTIPLE values like list of employee names")
print("-"*20)
# ---------------

my_dictionary_1 = {0:5, 1:"Python", 2:"online"}
# FOR Keys: We can use int, float, string, tuple
# FOR VALUES: In dictionary, we can store any type of values
my_dictionary_2 = {"duration": 5, "course": "Python", "mode": ["online", "offline"],
                   "trainer": {"fname": "abc", "lname": "xyz"}  }

print("my_dictionary_1:", my_dictionary_1, end="\n\n")
print("my_dictionary_2:", my_dictionary_2, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Dictionary PART-2")
print("Accessing individual values")
print("-"*20)
# ---------------
my_dictionary = {"duration": 5, "course": "Python", "mode": ["online", "offline"],
                   "trainer": {"fname": "abc", "lname": "xyz"}  }
print("my_dictionary:", my_dictionary, end="\n\n")

print("Duration:", my_dictionary["duration"], end="\n\n")

print("Course:", my_dictionary["course"]) # "Python"
print("3rd character in Course:", my_dictionary["course"][2], end="\n\n") # "t"

print("Mode:", my_dictionary["mode"])  # ["online", "offline"]
print("2nd mode in Mode:", my_dictionary["mode"][1])  # "offline"
print("4th character in 2nd mode in Mode:", my_dictionary["mode"][1][3], end="\n\n")  # "l"

print("Trainer:", my_dictionary["trainer"]) #  {"fname": "abc", "lname": "xyz"}
print("Last name of the Trainer:", my_dictionary["trainer"]["lname"]) #  "xyz"
print("2nd character in Last name of the Trainer:", my_dictionary["trainer"]["lname"][1], end="\n\n") #  "y"

print("#"*40, end="\n\n")
###########################
print("Dictionary PART-3")
print("METHODS present inside 'dict' class")
print("-"*20)
# ---------------

print(dir(dict), end="\n\n")
# OR
print(dir(my_dictionary))

print("#"*40, end="\n\n")
###########################

print("Dictionary PART-4")
print("Add/Remove/Update")
print("-"*20)
# ---------------

my_dictionary = {"duration": 5, "course": "Python" }
print("my_dictionary:", my_dictionary, end="\n\n")

print("Taking backup of main dictionary")
my_dictionary_backup = my_dictionary.copy()
print("my_dictionary_backup:", my_dictionary_backup, end="\n\n")

# Add and Update: Procedure is same.

# if key present then UPDATE else ADD
my_dictionary["course"] = "Java" # Key present so it will UPDATE
print("my_dictionary after updating course:", my_dictionary, end="\n\n")

# Key not present so it will add new
my_dictionary["mode"] = [ "online", "offline" ]
print("my_dictionary after adding mode:", my_dictionary, end="\n\n")

# Remove
my_dictionary.pop("duration")
print("my_dictionary after removing duration:", my_dictionary, end="\n\n")

print("Removing content of my_dictionary_backup")
my_dictionary_backup.clear()
print("my_dictionary_backup after removing all content:", my_dictionary_backup, end="\n\n")

print("#"*40, end="\n\n")
###########################
