"""
Write class "LogProcessClass", which is having below methods

How we need to use LogProcessClass is,

l1 = LogProcessClass("sample_data.log")
extracted_data = l1.extract_info() # This method should return list of tuples
l1.write_to_text_file("my_report_10.txt") # This method should write to text file
l1.write_to_json_file("my_report_11.json")# This method should write to json file
"""
"""
Write class "LogProcessClass", which is having below methods

How we need to use LogProcessClass is,

l1 = LogProcessClass("sample_data.log")
extracted_data = l1.extract_info() # This method should return list of tuples
l1.write_to_text_file("my_report_10.txt") # This method should write to text file
l1.write_to_json_file("my_report_11.json")# This method should write to json file

l2 = LogProcessClass("sample_data_2.log")
extracted_data = l2.extract_info() # This method should return list of tuples
l2.write_to_text_file("my_report_10.txt") # This method should write to text file
l2.write_to_json_file("my_report_11.json")# This method should write to json file

"""
print("Writing 'LogProcessClass' Release -1:")
print("-"*20)
# ---------------

class LogProcessClass:
    def __init__(self, log_file_path):
        # 1-way
        self.log_file_path = log_file_path
        # 2-way
        my_file_handle = open(file=log_file_path, mode="r")
        self.log_file_content = my_file_handle.readlines()
        my_file_handle.close()

l1 = LogProcessClass("sample_data.log")
print("Log file path:", l1.log_file_path, end="\n\n")
print("Log file content:", l1.log_file_content, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Writing 'LogProcessClass' Release -2:")
print("-"*20)
# ---------------

class LogProcessClass:
    def __init__(self, log_file_path):
        # 1-way
        self.log_file_path = log_file_path
        # 2-way
        my_file_handle = open(file=log_file_path, mode="r")
        self.log_file_content = my_file_handle.readlines()
        my_file_handle.close()

    def extract_info(self):
        my_list = []
        for each_line in self.log_file_content:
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
        return my_list


l1 = LogProcessClass("sample_data.log")

print("Log file path:", l1.log_file_path, end="\n\n")

print("Log file content:", l1.log_file_content, end="\n\n")

extracted_data = l1.extract_info()
print("extracted_data:", extracted_data, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Writing 'LogProcessClass' Release -3:")
print("-"*20)
# ---------------

class LogProcessClass:
    def __init__(self, log_file_path):
        # 1-way
        self.log_file_path = log_file_path
        # 2-way
        my_file_handle = open(file=log_file_path, mode="r")
        self.log_file_content = my_file_handle.readlines()
        my_file_handle.close()

    def extract_info(self):
        my_list = []
        for each_line in self.log_file_content:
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
        return my_list

    def write_to_text_file(self, output_file_path):
        # Get data
        extracted_data = self.extract_info()
        # Write to file
        my_out_file_handle = open(file=output_file_path, mode="w")
        print("IP", "DATE", "URL", sep="\t", file=my_out_file_handle)
        for each_line_tuple in extracted_data:
            ip = each_line_tuple[0]
            dt = each_line_tuple[1]
            url = each_line_tuple[2]
            print(ip, dt, url, sep="\t", file=my_out_file_handle)
        my_out_file_handle.close()

l1 = LogProcessClass("sample_data.log")

print("Log file path:", l1.log_file_path, end="\n\n")

print("Log file content:", l1.log_file_content, end="\n\n")

extracted_data = l1.extract_info()
print("extracted_data:", extracted_data, end="\n\n")

l1.write_to_text_file("my_report_7.txt")
print("Created my_report_7.txt. Please check")

print("#"*40, end="\n\n")
###########################
print("Writing 'FinalLogProcessClass' extending LogProcessClass in  Release -3:")
print("-"*20)
# ---------------

class FinalLogProcessClass(LogProcessClass):
    def write_to_json_file(self, output_file_path):
        # Get data
        extracted_data = self.extract_info()
        # Write to json file
        with open(file=output_file_path, mode="w") as my_out_file_handle:
            import json
            json.dump(extracted_data, my_out_file_handle)

l1 = FinalLogProcessClass("sample_data.log")

print("Log file path:", l1.log_file_path, end="\n\n")

print("Log file content:", l1.log_file_content, end="\n\n")

extracted_data = l1.extract_info()
print("extracted_data:", extracted_data, end="\n\n")

l1.write_to_text_file("my_report_7.txt")
print("Created my_report_7.txt. Please check", end="\n\n")

l1.write_to_json_file("my_report_8.json")
print("Created my_report_8.json. Please check", end="\n\n")

print("#"*40, end="\n\n")
###########################