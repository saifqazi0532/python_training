"""
Parallel execution:

IMPORTANT: In python, multithreading is not parallel
        but multithreading is supported

1) multithreading:
    https://docs.python.org/3/library/threading.html
2) multiprocessing:
    https://docs.python.org/3/library/multiprocessing.html
"""

"""
multithreading: When we run any program, it will create one process
and it will execute. This process/program, we can split and make it as
smaller programs and run parallely then we can increase the
speed of execution. each small program is called THREAD

IMPORTANT: In python, multithreading is not parallel
        but multithreading is supported
"""

"""
Why mulithreading is supported even though it is not parallel?
- while interpreter executing one thread, if that thread under
execution is waiting for some resources then interpreter
will not wait, instead it will take another thread for execution
- So, in multithreading, we are making use of WAITING TIME
of thread under execution

for complete parallel execution, we can make use of multiprocessing
"""

"""
We are creating 4 threads to access 4 apis developed in
14_program_on_rest_api_release_2.py.

To access all 4 apis, we wrote 15_program_on_accessing_rest_api.py
and we didnt use any multithreading there.

Now, same 15_program_on_accessing_rest_api.py,
we are using multithreading to access all 4 apis.
we are creating one thread for each api. so total, 4 threads
"""

print("Accessing all 4 apis using multithreading")
print("-"*20)
# ---------------

import time
start_time = time.time()

def api_1_function():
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

def api_2_function():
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

def api_3_function():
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

def api_4_function():
    try:
        import requests
        api_response = requests.post("http://127.0.0.1:5000/myrestapi4",
                                     json={"IP": "192.168.10.2", "DATE": '22/May/2026', "URL": "www.google.com"}
                                     )
        api_data = api_response.json()
        print(api_data)
    # except requests.exceptions.ConnectionError:
    except Exception as e:
        print("Not able to access myrestapi4. Error Message:", e, end="\n\n")
        print("""Before running this program,
        Please make sure to 14_program_on_rest_api_release_2.py""")


from threading import Thread
api_1_thread = Thread(target=api_1_function)
api_2_thread = Thread(target=api_2_function)
api_3_thread = Thread(target=api_3_function)
api_4_thread = Thread(target=api_4_function)

api_1_thread.start()
api_2_thread.start()
api_3_thread.start()
api_4_thread.start()
# start() will just start the thread and proceed to next line,
# it will not wait for that thread to complete

api_1_thread.join() # wait here, till complete its execution
api_2_thread.join()
api_3_thread.join()
api_4_thread.join()

end_time = time.time()
print("Total Time Taken:", end_time - start_time)

print("#"*40, end="\n\n")
###########################