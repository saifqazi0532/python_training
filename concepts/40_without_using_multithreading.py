"""

Without using multithreading, we are accessing all 4 APIs,
using multithreading, we are accessing all 4 APIs in 39_multithreading.py

In this program, we are accessing below APIs
which is developed in 14_program_on_rest_api_release_2.py

REST-API-1: Getting mytable data
    ENDPOINT-1: http://127.0.0.1:5000/myrestapi1

REST-API-2: Getting final_report_table  data
    ENDPOINT-2: http://127.0.0.1:5000/myrestapi2

REST-API-3: Getting both mytable data and final_report_table
    ENDPOINT-3: http://127.0.0.1:5000/myrestapi3

REST-API-4: Providing API add new record to my_table
    ENDPOINT-4: http://127.0.0.1:5000/myrestapi4
"""

print("Accessing myrestapi1:")
print("-"*20)
# ---------------

import time
start = time.time()

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi1")
    api_data = api_response.json()
    print(api_data)
# except requests.exceptions.ConnectionError:
except Exception as e:
    print("Not able to access myrestapi1. Error Message:", e, end="\n\n")
    print("""Before running this program,
    Please make sure to 14_program_on_rest_api_release_2.py""")
    # exit()

print("#"*40, end="\n\n")
###########################

print("Accessing myrestapi2:")
print("-"*20)
# ---------------

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi2")
    api_data = api_response.json()
    print(api_data)
# except requests.exceptions.ConnectionError:
except Exception as e:
    print("Not able to access myrestapi2. Error Message:", e, end="\n\n")
    print("""Before running this program,
    Please make sure to 14_program_on_rest_api_release_2.py""")
    # exit()

print("#"*40, end="\n\n")
###########################

print("Accessing myrestapi3:")
print("-"*20)
# ---------------

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi3")
    api_data = api_response.json()
    print(api_data)
# except requests.exceptions.ConnectionError:
except Exception as e:
    print("Not able to access myrestapi3. Error Message:", e, end="\n\n")
    print("""Before running this program,
    Please make sure to 14_program_on_rest_api_release_2.py""")
    # exit()

print("#"*40, end="\n\n")
###########################

print("Accessing myrestapi4:")
print("-"*20)
# ---------------

try:
    import requests
    api_response = requests.post("http://127.0.0.1:5000/myrestapi4",
                                 json={"IP": "192.168.10.2", "DATE": '22/May/2026', "URL":"www.google.com"}
                                 )
    api_data = api_response.json()
    print(api_data)
# except requests.exceptions.ConnectionError:
except Exception as e:
    print("Not able to access myrestapi4. Error Message:", e, end="\n\n")
    print("""Before running this program,
    Please make sure to 14_program_on_rest_api_release_2.py""")
    # exit()

end = time.time()
print("Time taken:", end-start)

print("#"*40, end="\n\n")
###########################