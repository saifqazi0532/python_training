"""
To capture the log use logging library
https://docs.python.org/3/library/logging.html
"""

print("Configuring logging library")
print("-"*20)
# ---------------

import logging
logging.basicConfig(filename='my_program_log.log',
                    filemode='w',
                    format="%(levelname)s : %(asctime)s : %(filename)s : %(message)s",
                    level=logging.DEBUG)

# create object of logger
my_logger = logging.getLogger('my_logger')
print("Configuration of logging library is completed")
print("We can now make use of 'my_logger' to write to log file")

print("#"*40, end="\n\n")
###########################

print("Writing test messages to log file for testing my_logger")
print("-"*20)
# ---------------

# All are writing to file
my_logger.info("This is test INFO message")
my_logger.debug("This is test DEBUG message")
my_logger.warning("This is test WARNING message")
my_logger.critical("This is test CRITICAL message")
my_logger.error("This is test ERROR message")

print("All test messages are written to my_program_log.log. Please check")

print("#"*40, end="\n\n")
###########################

print("Capturing Actual Program Log")
print("-"*20)
# ---------------

try:
    my_logger.info("Reached try block")
    my_logger.info("opening file handle")
    my_file_handle = open(file=r"D:\some\wrong\path.txt", mode="w")
    my_logger.info("File open success")
except Exception as e:
    my_logger.error(f"Reached except block. Got Error in try-block: '{e}' ")
    my_logger.info("We are using this block to handle file open error like file not found, permission error etc")
    my_logger.debug("Please check the file path provided in open() function")
else:
    my_logger.info("Reached else block")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
    my_logger.info("All write completed")
finally:
    my_logger.info("Reached finally-block")
    try:
        my_logger.info("Closing file handle")
        my_file_handle.close()
        my_logger.info("File close success")
    except Exception as e:
        my_logger.error(f"Not able to close file handle. error message is:'{e}'")

print("All logs are written to my_program_log.log")

print("#"*40, end="\n\n")
###########################