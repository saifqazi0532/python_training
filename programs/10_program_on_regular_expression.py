"""
Get data from sample_data.log

then

extract
IP
DATE
URL
using regular expression
"""

print("Programmatically make file path")
print("-"*20)
# ---------------

import os

# 1-way
abs_file_path = __file__ # This may not work in all the shell/terminal
# 2-way
abs_file_path = os.path.abspath( __file__ ) # This will work in any shell/terminal
print("abs_file_path: ", abs_file_path)

# Get parent directory
parent_dir = os.path.dirname(abs_file_path)
print("parent_dir: ", parent_dir)

sample_log_file_path = parent_dir + r"\sample_data.log"
print("sample_log_file_path: ", sample_log_file_path)

print("#"*40, end="\n\n")
###########################

print("Get data from sample_data.log")
print("-"*20)
# ---------------

my_log_file_handle = open(file=sample_log_file_path, mode="r")
file_content = my_log_file_handle.readlines()
my_log_file_handle.close()

print(file_content)

print("#"*40, end="\n\n")
###########################

print("JUST check whether each line is starting IP address using regular expression")
print("-"*20)
# ---------------
import re
for each_line in file_content:
    match_result = re.match(r'\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d', each_line)
    print("Each Line:", each_line)
    print("match_result: ", match_result)
    print("-"*10, end="\n\n")

# COMMENT
r"""
Regular expression

-------------
Identifiers: Shortcuts
-------------
\d -> use \d to tell any ONE digit between 0 to 9
\D -> use \D to tell any one ANY character except digits
. -> use . (DOT) to tell any ONE any character
\. -> use \. to tell strictly . DOT. Not any character
\s -> use \s to tell ONE space
\S -> use \S to tell any ONE character except space
\w -> use \w to tell any ONE character in this group of characters [a-zA-Z0-9_]
\W -> use \W to tell any ONE character except characters [a-zA-Z0-9_]
-------------

NOTE: If we dont have shortcuts for our requirement then
we need to create our own identifiers

Example of custom identifiers

[0-5] -> to tell any ONE number between 0 to 5
[a-z] -> to tell any one lower case letter
[A-Z] -> to tell any one upper case letter
[a0x9] -> to tell any one character in this group,
                It can be 'a' or '0' or 'x' or '9'
"""

print("#"*40, end="\n\n")
###########################
print("Example-2")
print("-"*20)
# ---------------
import re
for each_line in file_content:
    match_result = re.match(r'\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d', each_line)
    # OR
    match_result = re.match(r'\d{3}\.\d{3}\.\d{3}\.\d{3}', each_line)
    # OR
    match_result = re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', each_line)

    print("Each Line:", each_line)
    print("match_result: ", match_result)
    print("-"*10, end="\n\n")

# COMMENT
r"""
Regular expression

\d{3} -> \d 3 times
\d{1,3} -> It can be one or two or three digits
"""

print("#"*40, end="\n\n")
###########################
# ---------------
# Modifiers
# ---------------
# * -> use * to tell 0 or more times
# + -> use + to tell 1 or more times
# ? -> use  ? to tell 0 or one time
###########################

# ---------------
# Startswith and endswith
# ---------------
# ^ -> To tell startswith
# $ -> To tell endswith
###########################

# ---------------
# Example
# ---------------
# /^(([1-9]?\d|[12]\d\d)\.){3}([1-9]?\d|[12]\d\d)$
#
# 123.123.123.123   This will match
# 2345123.123.123.123   This will NOT match
# 123.123.123.12345   This will NOT match
###########################
# ---------------
# Example
# ---------------
# /^(([1-9]?\d|[12]\d\d)\.){3}([1-9]?\d|[12]\d\d)$
#
# [1-9]?\d|[12]\d\d\.[1-9]?\d|[12]\d\d\.[1-9]?\d|[12]\d\d\.[1-9]?\d|[12]\d\d
#
# ([1-9]?\d) | ([12]\d\d) . ([1-9]?\d) | ([12]\d\d) . ([1-9]?\d) | ([12]\d\d) . ([1-9]?\d) | ([12]\d\d)
# 127.0.0.1
###########################
print("Extract IP")
print("-"*20)
# ---------------
import re
for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        print(ip)

# COMMENT
r"""
put () to IP address to capture
This is called grouping
each group will be having index number starting with 1

"""
print("#"*40, end="\n\n")
###########################
print("Extract IP, DATE")
print("-"*20)
# ---------------
import re
for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4})', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        print(ip, dt)

# COMMENT
r"""
Pattern For Date: 26/Apr/2000

26
---
\d\d # Exactly 2 digits
\d{2} # Exactly 2 digits
[0-9][0-9] # Exactly 2 digits
[0-9]{2} # Exactly 2 digits
\d[0-9] # Exactly 2 digits
[0-9]\d # Exactly 2 digits

\d?\d # Minimum 1 maximum 2
[0-9]?[0-9] # Minimum 1 maximum 2
\d?[0-9] # Minimum 1 maximum 2
[0-9]?\d # Minimum 1 maximum 2
\d{1,2} # Minimum 1 maximum 2
[0-9]{1,2} # Minimum 1 maximum 2
---

Apr
---
[A-Z][a-z][a-z]
# OR
[A-Z][a-z]{2}
# OR
[a-zA-Z]{3}
# OR
(Jan|Feb|Mar|Apr|May)
---

"""
print("#"*40, end="\n\n")
###########################
print("Extract IP, DATE, URL")
print("-"*20)
# ---------------
import re
for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4}).*(http[s]?://[a-z./A-Z_]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        print(ip, dt, url)

# COMMENT
r"""

Patter For URL : http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF

http[s]?://[a-z./A-Z_]+

http[s]? -> s is optional
https? -> s is optional
(https)? -> exact word 'https' is optional
[https]? -> any one character in this group, which is also optional

"""
print("#"*40, end="\n\n")
###########################