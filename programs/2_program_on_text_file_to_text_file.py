"""
Get data from sample_data.log

then

extract
IP
DATE
URL

then
write extracted data to my_report_1.txt and my_report_2.csv

Expected content in my_report_1.txt
        IP                          DATE                            URL
123.123.123.123         26/Apr/2000             http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000             http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123         26/Apr/2000             http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000             http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000             http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000             http://www.jafsoft.com/asctortf/

Expected content in my_report_2.csv
IP,DATE,URL
123.123.123.123,26/Apr/2000,http://www.jafsoft.com/asctortf/
123.123.123.123,26/Apr/2000,http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123,26/Apr/2000,http://www.jafsoft.com/asctortf/
123.123.123.123,26/Apr/2000,http://www.jafsoft.com/asctortf/
123.123.123.123,26/Apr/2000,http://www.jafsoft.com/asctortf/
123.123.123.123,26/Apr/2000,http://www.jafsoft.com/asctortf/
"""
# print("Get data from sample_data.log")
# print("-"*20)
# # ---------------

# #my_log_file_handle = open(file="sample_data.log", mode="r")
# file_content = my_log_file_handle.readlines()
# my_log_file_handle.close()

# print(file_content)

# print("#"*40, end="\n\n")
###########################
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
print("Extract IP, DATE, URL")
print("-"*20)
# ---------------

for each_line in file_content:
    if each_line.startswith("123"):
        sp = each_line.split()
        print("sp:", sp)

        ip = sp[0]

        # Date
        raw_date = sp[3] # '[26/Apr/2000:00:23:48'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        # Url
        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        url = raw_url[1:-1]

        print(ip, dt, url)

print("#"*40, end="\n\n")
###########################
print("Extract IP, DATE, URL and write to file")
print("-"*20)
# ---------------

my_txt_file_handle = open(file="my_report_1.txt", mode="w")
my_csv_file_handle = open(file="my_report_2.csv", mode="w")

print("IP", "DATE", "URL", sep="\t", file=my_txt_file_handle)
print("IP", "DATE", "URL", sep=",", file=my_csv_file_handle)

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

        print(ip, dt, url, sep="\t", file=my_txt_file_handle)
        print(ip, dt, url, sep=",", file=my_csv_file_handle)

my_txt_file_handle.close()
my_csv_file_handle.close()

print("Created my_report_1.txt and my_report_2.csv. Please check")

print("#"*40, end="\n\n")
###########################