"""
Get data from sample_data.log

then

extract
IP
DATE
URL
using regular expression

then

send extracted data to database
"""

"""
How to communicate with database using python?
- We have libraries for each database

python-program  <--Communicate using library--> any databases

Example:
python-program  <--Communicate using library(oracledb)--> oracle database
python-program  <--Communicate using library(mysql-connector)--> mysql database
python-program  <--Communicate using library(sqlite3)--> sqlite database
"""

"""
We need one database.
- We can use SQLite database
"""

"""
How to create and communicate with SQLite database?

2 ways, we can create and communicate with SQLite database.
1st-way: Installing sqlite database software
2nd-way: WITHOUT Installing sqlite database software,
        using sqlite3 library, we can create and communicate with SQLite database.
"""

"""
About SQLite database
- SQLite database is lightweight database
- SQLite database will not run any database server
- SQLite database is just one file, on this file, we can run all SQL queries
- Since SQLite database is not running any server,
    we can't access through network

IMPORTANT: Since, SQLite database is just one file, python library
    will be able create database. but other databases this will not work.
    for other databases, we need to have database and credentials
    like username, passowrd, database name, host, port.
"""
print("Create database and table")
print("-"*20)
# ---------------
import sqlite3

print("Creating/Connecting to database 'my_database.db'")
my_db_connection = sqlite3.connect(r'my_database.db')
print("Done", end="\n\n")

print("Creating cursor object")
my_db_cursor = my_db_connection.cursor()
print("Done", end="\n\n")

print("Create table if not present")
my_query="""
create table if not exists my_table (
IP varchar(100),
DATE varchar(100),
URL varchar(100)
)
"""
my_db_cursor.execute(my_query)
print("Done", end="\n\n")

print("#"*40, end="\n\n")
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

print("Extract IP, DATE, URL and insert to database")
print("-"*20)
# ---------------
import re
for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4}).*(http[s]?://[a-z./A-Z_]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        my_query =f"insert into my_table values('{ip}','{dt}','{url}')"
        print("my_query: ", my_query)
        my_db_cursor.execute(my_query)
        print("One record inserted", end="\n\n")

my_db_connection.commit()
print("All records inserted. Please check database")

print("#"*40, end="\n\n")
###########################
print("get data from database")
print("-"*20)
# ---------------

my_query = "select * from my_table"
my_db_cursor.execute(my_query)
my_db_result = my_db_cursor.fetchall()
my_db_cursor.close()

print(my_db_result)

print("#"*40, end="\n\n")