"""
Assume, we are regularly getting log files,
from each file, we need to extract information
then based on requirement, we may need to,
write to json file or text file.

We planned for 3 functions here

Function-1:
write a function 'extract_info_function', which takes,
one argument log_file_path then
that function should extract information then
it should return extracted information in list of tuples

Function-2:
write a function 'to_txt()'' which takes 2 arguments,
1 is extracted data and other one is output_file_path
function should write extracted data to output file

Function-3:
write a function 'to_json()'' which takes 2 arguments,
1 is extracted data and other one is output_file_path
function should write extracted data to output file
"""
print("Writing Function-1: 'extract_info_function'")
print("-"*20)
# ---------------

def extract_info_function(log_file_path):
    """
    This  function will read log file and extract information
    and returns extracted information in list of tuples
    :param log_file_path:
    :return list of tuples:
    """
    # ---------------
    # preparing file path
    # ---------------
    import os
    abs_file_path = os.path.abspath(__file__)  # This will work in any shell/terminal
    # print("abs_file_path: ", abs_file_path)
    # Get parent directory
    parent_dir = os.path.dirname(abs_file_path)
    # print("parent_dir: ", parent_dir)
    sample_log_file_path = parent_dir + "\\" + log_file_path
    # print("sample_log_file_path: ", sample_log_file_path)
    ###########################

    # ---------------
    # Get data from log file
    # ---------------
    my_log_file_handle = open(file=sample_log_file_path, mode="r")
    file_content = my_log_file_handle.readlines()
    my_log_file_handle.close()
    ###########################

    # ---------------
    # Extract Info
    # ---------------
    my_list = []
    for each_line in file_content:
        if each_line.startswith("123"):
            sp = each_line.split()
            # print("sp:", sp)

            ip = sp[0]

            # Date
            raw_date = sp[3]  # '[26/Apr/2000:00:23:48'
            start_index = 1
            end_index = raw_date.find(":")
            dt = raw_date[start_index:end_index]

            # Url
            raw_url = sp[10]  # '"http://www.jafsoft.com/asctortf/"'
            url = raw_url[1:-1]

            each_line_tuple = (ip, dt, url)
            my_list.append(each_line_tuple)
    ###########################
    # ---------------
    # Return extracted information
    # ---------------
    return my_list
    ###########################

print("#"*40, end="\n\n")
###########################

print("Testing Function-1: 'extract_info_function'")
print("-"*20)
# ---------------

received_data = extract_info_function("sample_data.log")
print(received_data)

print("#"*40, end="\n\n")
###########################
print("Writing Function-2: write_to_txt_function")
print("-"*20)
# ---------------

def write_to_txt_function(extracted_data, output_file_path):
    """
    This function will take extracted data and
    write to txt file
    :param extracted_data:
    :param output_file_path:
    :return None:
    """
    my_out_file_handle = open(file=output_file_path, mode="w")
    print("IP", "DATE", "URL", sep="\t", file=my_out_file_handle)
    for each_line_tuple in extracted_data:
        ip = each_line_tuple[0]
        dt = each_line_tuple[1]
        url = each_line_tuple[2]
        print(ip, dt, url, sep="\t", file=my_out_file_handle)
    my_out_file_handle.close()

print("#"*40, end="\n\n")
###########################

print("Testing Function-2: write_to_txt_function")
print("-"*20)
# ---------------

# Get extracted data
received_data = extract_info_function("sample_data.log")
# pass extracted data and out file path
write_to_txt_function(received_data, "my_report_5.txt")
print("Created my_report_5.txt, Please check")

print("#"*40, end="\n\n")
###########################
print("Writing Function-3: write_to_json_function")
print("-"*20)
# ---------------

def write_to_json_function(extracted_data, output_file_path):
    """
    This function will take extracted data and
    write to json file
    :param extracted_data:
    :param output_file_path:
    :return None:
    """
    # 1-way: Where we need to close file handle manually
    # my_out_file_handle = open(file=output_file_path, mode="w")
    # import json
    # json.dump(extracted_data, my_out_file_handle)
    # my_out_file_handle.close()

    # 2-way: Automatically, file handle will get closed
    with open(file=output_file_path, mode="w") as my_out_file_handle:
        import json
        json.dump(extracted_data, my_out_file_handle)

print("#"*40, end="\n\n")
###########################

print("Testing Function-3: write_to_json_function")
print("-"*20)
# ---------------

# Get data
received_data = extract_info_function("sample_data.log")
# pass both data and out file to function
write_to_json_function(received_data, "my_report_6.json")
print("Created my_report_6.json, Please check")

print("#"*40, end="\n\n")
###########################
