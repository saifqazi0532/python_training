"""
We are planning to create 4 REST-API

REST-API-1: Getting mytable data
    ENDPOINT-1: http://127.0.0.1:5000/myrestapi1

REST-API-2: Getting final_report_table  data
    ENDPOINT-2: http://127.0.0.1:5000/myrestapi2

REST-API-3: Getting both mytable data and final_report_table
    ENDPOINT-3: http://127.0.0.1:5000/myrestapi3

REST-API-4: Providing API add new record to my_table
    ENDPOINT-4: http://127.0.0.1:5000/myrestapi4
"""

# ---------------
# Create App
# ---------------
import flask
my_rest_api_app = flask.Flask("MyRESTAPI")
###########################

# ---------------
# REST-API-1: Getting mytable data
#     ENDPOINT-1: http://127.0.0.1:5000/myrestapi1
# ---------------
@my_rest_api_app.route("/myrestapi1", methods=['GET'])
def myrestapi1():
    import sqlite3
    my_db_connection = sqlite3.connect("my_database.db")
    my_db_cursor = my_db_connection.cursor()
    my_query = "SELECT * FROM my_table"
    my_db_cursor.execute(my_query)
    my_db_result = my_db_cursor.fetchall()
    my_db_connection.close()
    return flask.jsonify(my_db_result)
###########################

# ---------------
# REST-API-2: Getting final_report_table  data
#     ENDPOINT-2: http://127.0.0.1:5000/myrestapi2
# ---------------
@my_rest_api_app.route("/myrestapi2", methods=['GET'])
def myrestapi2():
    import sqlite3
    my_db_connection = sqlite3.connect("my_database.db")
    my_db_cursor = my_db_connection.cursor()
    my_query = "SELECT * FROM final_report_table"
    my_db_cursor.execute(my_query)
    my_db_result = my_db_cursor.fetchall()
    my_db_connection.close()
    return flask.jsonify(my_db_result)
###########################

# ---------------
# REST-API-3: Getting both mytable data and final_report_table
#     ENDPOINT-3: http://127.0.0.1:5000/myrestapi3
# ---------------
@my_rest_api_app.route("/myrestapi3", methods=['GET'])
def myrestapi3():
    import sqlite3
    my_db_connection = sqlite3.connect("my_database.db")
    my_db_cursor = my_db_connection.cursor()

    my_query = "SELECT * FROM my_table"
    my_db_cursor.execute(my_query)
    my_db_result_1 = my_db_cursor.fetchall()

    my_query = "SELECT * FROM final_report_table"
    my_db_cursor.execute(my_query)
    my_db_result_2 = my_db_cursor.fetchall()

    my_db_data = {"my_table": my_db_result_1, "final_report_table": my_db_result_2}

    my_db_connection.close()
    return flask.jsonify(my_db_data)
###########################

# ---------------
# REST-API-4: Providing API add new record to my_table
#     ENDPOINT-4: http://127.0.0.1:5000/myrestapi4
# ---------------
@my_rest_api_app.route("/myrestapi4", methods=['POST'])
def myrestapi4():
    """
    Our Plan:
    Task-1: Receive new record sent by end user
    Task-2: Check whether record already exists
    Task-3: Add new record to database

     Example new_record sent by end user
     {"IP": "192.168.1.10", "DATE": 22/May/2026', "URL":"www.google.com"}
    """
    # ---------------
    # Task-1: Receive new record sent by end user
    # ---------------
    new_record = flask.request.get_json()
    ip = new_record["IP"]
    dt = new_record["DATE"]
    url = new_record["URL"]
    ###########################

    # ---------------
    # Task-2: Check whether record already exists
    # ---------------
    import sqlite3
    my_db_connection = sqlite3.connect("my_database.db")
    my_db_cursor = my_db_connection.cursor()
    my_query = f"SELECT * FROM my_table WHERE IP ='{ip}'"
    my_db_cursor.execute(my_query)
    my_db_result = my_db_cursor.fetchone() # return None if no record
    if my_db_result is None:
        my_query = f"insert into my_table values ('{ip}', '{dt}', '{url}')"
        my_db_cursor.execute(my_query)
        my_db_connection.commit()
        my_db_connection.close()
        return flask.jsonify("New record added to database")
    else:
        my_db_connection.close()
        return flask.jsonify("Record already exists")

    # Other Way
    # SELECT COUNT(*) FROM my_table WHERE IP='123.123.123.123'
    ###########################

###########################


# ---------------
# Run builtin web server
# ---------------
my_rest_api_app.run() # default host="127.0.0.1", port=5000
# my_rest_api_app.run(host="192.168.10.12", port=1234)
# Example of production server: https://gunicorn.org/
###########################