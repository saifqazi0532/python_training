"""
Assume, we are regularly getting log files, which we need to process

Write log_process_function which takes one argument,
log_file_path.
that function should read log file
then it should extract information
then it should write extracted information to text file
"""

print("Writing log_process_function")
print("-"*20)
# ---------------

def log_process_function(log_file_path, output_file_path):
    """
    This function will read log file and extract information
    then it will write extracted information to text file
    :param log_file_path:
    :return my_dictionary::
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
    # Extract Info and write to file
    # ---------------
    my_out_file_handle = open(file=output_file_path, mode="w")
    print("IP", "DATE", "URL", sep="\t", file=my_out_file_handle)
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
            print(ip, dt, url, sep="\t", file=my_out_file_handle)
    my_out_file_handle.close()
    ###########################

print("#"*40, end="\n\n")
###########################

print("Testing log_process_function")
print("-"*20)
# ---------------

log_process_function("sample_data.log", "my_report_4.txt")
print("Created 'my_report_4.txt', Please check")

print("#"*40, end="\n\n")
###########################
