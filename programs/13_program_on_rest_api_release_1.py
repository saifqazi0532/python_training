"""
Python for web development
"""

"""
Python for web development which includes
- developing websites
- developing rest api
- developing microservices
"""

"""
We have many web frameworks in python.
Few popular frameworks are
1. flask
    https://pypi.org/project/Flask/
2. fastapi
    https://pypi.org/project/fastapi/
3. django
    https://pypi.org/project/Django/
and many more
"""

"""
Above frameworks are suited for
1. flask : Small framework
    - developing websites
    - developing rest api
    - developing microservices
2. fastapi : Small framework
    - developing rest api
    - developing microservices
3. django : BIG framework (MVT: Model View Template)
    - developing websites
    - developing rest api
    - developing microservices
"""

"""
We are learning flask-framework for rest api development.
"""

"""
Example to understand the term API or REST-API

Suppose, we need to provide access to our database with others/public
then how we can provide access to our database with others/public?

one option is, we can create separate credentials with restricted permissions
and we can share it with others/public.
- This option is made for within team, project, organization.
- This option is not made for others/public.
"""

"""
We got other procedures/styles/designs/architectures and names are
1. SOAP: Simple Object Access Protocol
2. REST: REpresentational State Transfer

both are called procedures/styles/designs/architectures

both tells to introduce some INTERFACE (like MAIN DOOR to our house)
like
our-app/our-db   <-INTERFACE->  others/public
This INTERFACE is also called as APPLICATION PROGRAMMING INTERFACE (API)

both tells how to implement such interface
"""

"""
REST came after SOAP
- REST is easy to implement and manage
- REST is popular
"""

"""
Python web frameworks like flask, fastapi, django and many other
already implemented REST architecture.

So, we just need to know how to create REST-API using above frameworks
"""
"""
Webserver:
flask framework will be having builtin web server, which we can use it
for development purpose. we SHOULD NOT use it for production deployment
"""

"""
We have something like HTTP worldwide web standards which
we need to follow. In that one is, HTTP Methods
HTTP Methods
GET
POST
PUT
PATCH
DELETE
"""

"""
Suppose we are planning to provide COMPLETE-ACCESS/FULL-ACCESS to
our database.

COMPLETE-ACCESS/FULL-ACCESS means
- Providing access to CREATE new record in our database
- Providing access to READ existing record in our database
- Providing access to UPDATE existing record in our database
- Providing access to DELETE existing record in our database
"""

"""
HTTP METHODS to use

- POST:                Providing access to CREATE new record in our database
- GET:                   Providing access to READ existing record in our database
- PUT/PATCH:      Providing access to UPDATE existing record in our database
- DELETE:               Providing access to DELETE existing record in our database
"""
"""
2 terminologies
URL: refers complete application
END POINT: refers part of the application
"""

"""
flask builtin server:
IP: 127.0.0.1
port: 5000
URL: http://127.0.0.1:5000
"""

"""
We are planning to create 3 REST-API

REST-API-1: Getting mytable data
    ENDPOINT-1: http://127.0.0.1:5000/myrestapi1

REST-API-2: Getting final_report_table  data
    ENDPOINT-2: http://127.0.0.1:5000/myrestapi2

REST-API-3: Getting both mytable data and final_report_table
    ENDPOINT-3: http://127.0.0.1:5000/myrestapi3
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

# We can access below endpoints
# http://127.0.0.1:5000/myrestapi1
# http://127.0.0.1:5000/myrestapi2
# http://127.0.0.1:5000/myrestapi3

# ---------------
# Run builtin web server
# ---------------
my_rest_api_app.run() # default host="127.0.0.1", port=5000
# my_rest_api_app.run(host="192.168.10.12", port=1234)
# Example of production server: https://gunicorn.org/
###########################
