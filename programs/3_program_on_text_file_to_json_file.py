"""
Get data from sample_data.log

then

extract
IP
DATE
URL

then
make dictionary

then
write that dictionary to my_report_3.json

Expected Dictionary:
my_dictionary=
{
    0 : ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    1 : ('123.123.123.123', '26/Apr/2000', 'http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF'),
    2 : ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    3 : ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    4 : ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    5 : ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/')
}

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

print("Extract IP, DATE, URL and making dictionary")
print("-"*20)
# ---------------
my_dictionary = {}
key = 0
for each_line in file_content:
    if each_line.startswith("123"):
        sp = each_line.split()
        # print("sp:", sp)

        ip = sp[0]

        # Date
        raw_date = sp[3] # '[26/Apr/2000:00:23:48'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        # Url
        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        url = raw_url[1:-1]

        each_line_tuple = (ip, dt, url)
        my_dictionary[key] = each_line_tuple
        key = key + 1

print(my_dictionary)

print("#"*40, end="\n\n")
###########################

# ---------------
# >>> # Our Plan
# ---------------
# >>> my_dictionary = {}
# >>> # 1st iteration
# >>> each_line_tuple = ('ip', 'dt', 'url')
# >>> my_dictionary[0] = each_line_tuple
# >>> my_dictionary
# {0: ('ip', 'dt', 'url')}
# >>> # 2nd iteration
# >>> each_line_tuple = ('ip', 'dt', 'url')
# >>> my_dictionary[1] = each_line_tuple
# >>> my_dictionary
# {0: ('ip', 'dt', 'url'), 1: ('ip', 'dt', 'url')}
# >>>
###########################
# ---------------
# 'json' library
# ---------------
# - Using 'json' library, we can write numbers, string, list, tuple, dictionary
# - If we have data in any other types like set, frozenset etc
#   then convert to any one the types mentioned above and write
#   using 'json' library
# - some of the other libraries also provide option for
#   reading and writing to 'json' file. example pandas library
###########################

print("Writing to my_report_3.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="my_report_3.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle) # write method

my_json_file_handle.close()

print("Created my_report_3.json, Please check")

print("#"*40, end="\n\n")
###########################
print("Reading from my_report_3.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="my_report_3.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle) # load() method is for reading
print("json_file_content:", json_file_content, end="\n\n")
print("type of json_file_content:", type(json_file_content), end="\n\n")

my_json_file_handle.close()


print("#"*40, end="\n\n")
###########################
