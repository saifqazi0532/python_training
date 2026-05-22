"""
Program on tabular data processing using pandas
"""

"""
Problem Statement:

Get data from below sources
my_report_1.txt
my_report_2.csv
my_report_3.json
my_database
web_scraping.json

merge all files content and produce single report in below format
final_report.csv
final_report.xlsx
final_report.json
final_report.xml
final_report.html
and also
create new table in database and insert consolidated data
"""

print("Get data from my_report_1.txt: Step-1")
print("-"*20)
# ---------------

import pandas as pd
final_my_report_1_df = pd.read_csv("my_report_1.txt", sep="\t") # default sep=","
print(final_my_report_1_df)

print("#"*40, end="\n\n")
###########################
print("Get data from my_report_2.csv: Step-1")
print("-"*20)
# ---------------

import pandas as pd
final_my_report_2_df = pd.read_csv("my_report_2.csv") # default sep=","
print(final_my_report_2_df)

print("#"*40, end="\n\n")
###########################
print("Get data from my_report_3.json: Step-1")
print("Reading from json file")
print("-"*20)
# ---------------

import pandas as pd
final_my_report_3_df = pd.read_json("my_report_3.json")
print(final_my_report_3_df)

print("#"*40, end="\n\n")
###########################

print("Get data from my_report_3.json: Step-2")
print("Rotate DataFrame")
print("-"*20)
# ---------------

final_my_report_3_df = final_my_report_3_df.transpose()
print(final_my_report_3_df)

print("#"*40, end="\n\n")
###########################

print("Get data from my_report_3.json: Step-3")
print("Get current column names")
print("-"*20)
# ---------------

print(final_my_report_3_df.columns)

print("#"*40, end="\n\n")
###########################

print("Get data from my_report_3.json: Step-4")
print("Get current column names after renaming the columns")
print("-"*20)
# ---------------
final_my_report_3_df.columns = ["IP", "DATE", "URL"]
print(final_my_report_3_df.columns)

print("#"*40, end="\n\n")
###########################
print("Get data from my_database: Step-1")
print("-"*20)
# ---------------

import sqlite3
my_db_connection = sqlite3.connect("my_database.db")

import pandas as pd
final_my_database_df = pd.read_sql_query("select * from my_table", my_db_connection)
print(final_my_database_df)

print("#"*40, end="\n\n")
###########################
# print("Get data from web_scraping.json: Step-1")
# print("-"*20)
# # ---------------
#
# import pandas as pd
# final_web_scraping_df = pd.read_json("web_scraping.json")
# print(final_web_scraping_df)
#
# print("#"*40, end="\n\n")
# ###########################

# ---------------
# Error in above code
# ---------------
# -  pandas library can't bring web_scraping.json
#  file content into tabular format. so it will throw error
# - Since, we want to produce reports in tabular format like
#   csv, xlsx etc, we are reading using json library and
#   bringing it into tabular format
###########################

print("Get data from web_scraping.json: Step-1")
print("Reading using json library")
print("-"*20)
# ---------------

my_json_file_handle = open(file="web_scraping.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle)

my_json_file_handle.close()

print(json_file_content)

print("#"*40, end="\n\n")
###########################
# ---------------
# Our Plan
# ---------------
# ['Title', 'First_Paragraph', 'Top_Menu', 'All_Paragraphs', 'All_Urls']
#
# >>> # Our Plan
# >>> D = {'Title' : "my title" , 'First_Paragraph': "my paragraph", 'Top_Menu': ["m1", "m2"], 'All_Paragraphs': ["p1", "p2"], 'All_Urls': ["url1", "url2"]}
# >>>
# >>> D
# {'Title': 'my title', 'First_Paragraph': 'my paragraph', 'Top_Menu': ['m1', 'm2'], 'All_Paragraphs': ['p1', 'p2'], 'All_Urls': ['url1', 'url2']}
# >>>
#
# >>> # Keep Title and First_Paragraph also in list
# >>> D['Title'] = [ D['Title'] ]
# >>> D['First_Paragraph'] = [ D['First_Paragraph'] ]
# >>> D
# {'Title': ['my title'], 'First_Paragraph': ['my paragraph'], 'Top_Menu': ['m1', 'm2'], 'All_Paragraphs': ['p1', 'p2'], 'All_Urls': ['url1', 'url2']}
# >>> dir(dict)
#
# >>> D.values()
# dict_values([['my title'], ['my paragraph'], ['m1', 'm2'], ['p1', 'p2'], ['url1', 'url2']])
# >>> import pandas as pd
# >>> df = pd.DataFrame(D.values())
# >>> df
#               0     1
# 0      my title   NaN
# 1  my paragraph   NaN
# 2            m1    m2
# 3            p1    p2
# 4          url1  url2
# >>> df = df.transpose()
# >>> df
#           0             1   2   3     4
# 0  my title  my paragraph  m1  p1  url1
# 1       NaN           NaN  m2  p2  url2
#
# >>> df.columns = D.keys()
# >>> df
#       Title First_Paragraph Top_Menu All_Paragraphs All_Urls
# 0  my title    my paragraph       m1             p1     url1
# 1       NaN             NaN       m2             p2     url2
# >>>
###########################

print("Get data from web_scraping.json: Step-2")
print("Creating DataFrame class object")
print("-"*20)
# ---------------

# Keep Title and First_Paragraph also in list
json_file_content['Title'] = [ json_file_content['Title'] ]
json_file_content['First_Paragraph'] = [ json_file_content['First_Paragraph'] ]

import pandas as pd
final_web_scraping_df = pd.DataFrame(json_file_content.values())
final_web_scraping_df = final_web_scraping_df.transpose()
final_web_scraping_df.columns = json_file_content.keys()

print(final_web_scraping_df)

print("#"*40, end="\n\n")
###########################
# ---------------
# Merging plan
# ---------------
# Merge below 4 data vertically(one below the other)
# final_my_report_1_df
# final_my_report_2_df
# final_my_report_3_df
# final_my_database_df

# Merge below data with above merged data: Horizontally(It will become new columns)
# final_web_scraping_df
###########################

print("Merging: Step-1")
print("-"*20)
# ---------------

import pandas as pd
all_in_one_df = pd.concat([final_my_report_1_df, final_my_report_2_df, final_my_report_3_df, final_my_database_df], ignore_index=True, axis=0)
# ignore_index=True : each data will be having their own index
# ignore that and assign new index
print(all_in_one_df)

# axis=0 # Vertical merging
# axis=1 # Horizontal merging

print("#"*40, end="\n\n")
###########################

print("Merging: Step-2")
print("-"*20)
# ---------------

import pandas as pd
all_in_one_df = pd.concat([all_in_one_df, final_web_scraping_df], axis=1)
print(all_in_one_df)

print("#"*40, end="\n\n")
###########################
print("Empty Cells: Step-1")
print("Check whether each cell is empty or not")
print("-"*20)
# ---------------

print(all_in_one_df.isnull())

print("#"*40, end="\n\n")
###########################

print("Empty Cells: Step-2")
print("Total empty cells: Columnwise")
print("-"*20)
# ---------------

print(all_in_one_df.isnull().sum())

print("#"*40, end="\n\n")
###########################

print("Empty Cells: Step-3")
print("Total empty cells")
print("-"*20)
# ---------------

print(all_in_one_df.isnull().sum().sum())

print("#"*40, end="\n\n")
###########################


print("Empty Cells: Step-4")
print("Fill empty cell with dummy data")
print("-"*20)
# ---------------

all_in_one_df = all_in_one_df.fillna("Dummy Data")
print(all_in_one_df)

print("#"*40, end="\n\n")
###########################
print("Write to files and database")
print("-"*20)
# ---------------

all_in_one_df.to_csv("final_report.csv", index=False)
all_in_one_df.to_excel("final_report.xlsx", index=False)

all_in_one_df.to_json("final_report_1.json")
tmp_df = all_in_one_df.transpose()
tmp_df.to_json("final_report_2.json")

all_in_one_df.to_xml("final_report.xml")
all_in_one_df.to_html("final_report.html")

all_in_one_df.to_sql("final_report_table", con=my_db_connection, if_exists="replace", index=False)

print("""
Created below files and new table in database.

final_report.csv
final_report.xlsx
final_report.json
final_report.xml
final_report.html
and also
created new table 'final_report_table' in database please check
""")

print("#"*40, end="\n\n")
###########################

