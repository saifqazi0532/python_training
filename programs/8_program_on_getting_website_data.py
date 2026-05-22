"""
Get the data from website

requests library:
https://pypi.org/project/requests/#description
"""
print("Get the data from website")
print("-"*20)
# ---------------

import requests
response = requests.get("http://www.python.org")
web_content = response.text
print(web_content)

print("#"*40, end="\n\n")
###########################