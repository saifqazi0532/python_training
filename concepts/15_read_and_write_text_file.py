"""
Read and write text file: file which is having word, sentences and paragraphs.
"""
"""
We need to follow 3 steps:
Step-1: Connect to file
Step-2: Read and write
Step-3: Disconnect
"""

"""
We have functions/methods for below 3 steps
Step-1: Connect to file
    - open() function
Step-2: Read and write
    - FOR WRITING: 1) write() method 2) writelines() method 3) print() function
    - FOR READING: 1) read() method 2) readlines() method 3) readline() method
Step-3: Disconnect
    - close() method
"""

"""
- FOR WRITING:
    1) write() method : to write SINGLE value
    2) writelines() method: to write MULTIPLE Values (list/tuple etc)
    3) print() function : to write SINGLE and MULTIPLE Values

- FOR READING:
    1) read() method: Return entire file content in ONE string
    2) readlines() method: Return entire file content in ONE List
    3) readline() method: Read one line
    """

# ---------------
# Different modes
# ---------------
# mode 'w':
#   - It is write only mode
#   - It will create new file
#   - IMPORTANT: It will erase existing file content
#
# mode 'r':
#   - It is read only mode
#   - It will NOT create new file
#
# mode 'a':
#   - It is Append/write only mode
#   - It will create new file only if file not present
#   - It will append to existing file content
#
# NOTE: if we add '+' to each mode then it will enable both read & write mode
#   Example: 'w+', 'r+', 'a+'
#   Using same file handle, we can call read as, well as write methods
###########################

print("Writing to file")
print("-"*20)
# ---------------

# Step-1: Connect to file
# ---------------
my_file_handle = open(file=r"my_out_file.txt", mode="w")
# r -> raw string, it will keep \n\t etc. as it is

# Step-2: write
# ---------------
# Our data
x = 10
y = "python"

# 1) write() method : to write SINGLE value
my_file_handle.write(str(x)+"\n") # we need to pass string
my_file_handle.write(y+"\n")

# 2) writelines() method: to write MULTIPLE Values (list/tuple etc)
my_list = [str(x)+"\n", y+"\n"]
my_file_handle.writelines(my_list)

# 3) print() function : to write SINGLE and MULTIPLE Values
print(x, y, 20, "Java", sep="\n", file=my_file_handle) # It will write to file, NOT to console
# no need to convert x & 20 to string. print will take of it

# Step-3: Disconnect
# ---------------
my_file_handle.close()

print("Created my_out_file.txt, Please check")

print("#"*40, end="\n\n")
###########################
print("Reading from file")
print("1) read() method: Return entire file content in ONE string")
print("-"*20)
# ---------------

# Step-1: Connect to file
# ---------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ---------------
file_content = my_file_handle.read()
print("file_content:", file_content, sep="\n", end="\n\n")
print("file_content in raw format:", repr(file_content), sep="\n", end="\n\n")

# Step-3: Disconnect
# ---------------
my_file_handle.close()

print("#"*40, end="\n\n")
###########################

print("Reading from file")
print("2) readlines() method: Return entire file content in ONE List")
print("-"*20)
# ---------------

# Step-1: Connect to file
# ---------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ---------------
file_content = my_file_handle.readlines()
print("file_content:", file_content, sep="\n", end="\n\n")

# Step-3: Disconnect
# ---------------
my_file_handle.close()

print("#"*40, end="\n\n")
###########################
print("Reading from file")
print("3) readline() method: Read one line")
print("-"*20)
# ---------------

# Step-1: Connect to file
# ---------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ---------------
file_content = my_file_handle.readline()
print("1st line:", file_content)

file_content = my_file_handle.readline()
print("2nd line:", file_content)

file_content = my_file_handle.readline()
print("3rd line:", file_content)

# Step-3: Disconnect
# ---------------
my_file_handle.close()

print("#"*40, end="\n\n")
###########################


print("Reading from file")
print("Reading line by line using for-loop")
print("-"*20)
# ---------------

# Step-1: Connect to file
# ---------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ---------------
for each_line in my_file_handle: # every iteration, it will read one line
    print("Each_line:", each_line)

# Step-3: Disconnect
# ---------------
my_file_handle.close()

print("#"*40, end="\n\n")
###########################