"""
2 things here,
1. list of directories where import will search
2. How to add new location
"""

"""
'import' will make use list of directories
specified in sys.path list
"""

print("1. list of directories where import will search")
print("-"*20)
# ---------------

import sys
print(sys.path)

print("#"*40, end="\n\n")
###########################

print("2. How to add new location")
print("-"*20)
# ---------------

import sys

new_location_1 = r"C:\mylib1"
sys.path.append(new_location_1)

new_location_2 = r"C:\mylib2"
sys.path.append(new_location_2)
print(sys.path)

print("#"*40, end="\n\n")
###########################