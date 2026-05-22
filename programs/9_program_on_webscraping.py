"""
Program on webscraping using beautifulsoup4 library
Documentation: https://pypi.org/project/beautifulsoup4/
"""

"""
Problem statement:
1. Get title
2. Get first paragraph
3. Get top menu
4. Get all paragraphs
5. Get all urls
put extracted data in web_scraping.json file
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

print("Create object of beautifulsoup class and store web_content inside that object")
print("-"*20)
# ---------------

from bs4 import BeautifulSoup
soup = BeautifulSoup(web_content, 'html.parser')
print(soup)

print("#"*40, end="\n\n")
###########################

print("Entire website content")
print("-"*20)
# ---------------

print(soup.get_text())

print("#"*40, end="\n\n")
###########################
print("Task-1. Get title: Step-1")
print("Get 1st occurrance of title tag on entire data")
print("-"*20)
# ---------------

print(soup.title)

print("#"*40, end="\n\n")
###########################

print("Task-1. Get title: Step-2")
print("Get  title tag within head")
print("-"*20)
# ---------------

print(soup.head.title) # <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
###########################

print("Task-1. Get title: Step-3")
print("Get  title tag text")
print("-"*20)
# ---------------

final_title_tag_text = soup.head.title.text
print("final_title_tag_text:", final_title_tag_text, end="\n\n") # Welcome to Python.org
print("type of final_title_tag_text:", type(final_title_tag_text), end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Task-2. Get first paragraph: Step-1")
print("Reducing website content: Take 1st div tag")
print("-"*20)
# ---------------

reduced_content_1 = soup.body.div
print(reduced_content_1)

print("#"*40, end="\n\n")
###########################

print("Task-2. Get first paragraph: Step-2")
print("Reducing website content: Take header tag")
print("-"*20)
# ---------------

reduced_content_2 = reduced_content_1.header
print(reduced_content_2)

print("#"*40, end="\n\n")
###########################

print("Task-2. Get first paragraph: Step-3")
print("Reducing website content: Take div tag within header tag")
print("-"*20)
# ---------------

reduced_content_3 = reduced_content_2.div
print(reduced_content_3)

print("#"*40, end="\n\n")
###########################

print("Task-2. Get first paragraph: Step-4")
print("Reducing website content: Take div tag where class=introduction")
print("-"*20)
# ---------------

reduced_content_4 = reduced_content_3.find(class_="introduction")
print(reduced_content_4)

print("#"*40, end="\n\n")
###########################

print("Task-2. Get first paragraph: Step-5")
print("Taking first paragraph")
print("-"*20)
# ---------------

final_first_paragraph = reduced_content_4.p.text

print("final_first_paragraph:", final_first_paragraph, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Task-3. Get top menu: Step-1")
print("Reducing content, taking 1st div tag within body tag")
print("-"*20)
# ---------------

reduced_content_1 = soup.body.div
print(reduced_content_1)

print("#"*40, end="\n\n")
###########################

print("Task-3. Get top menu: Step-2")
print("Reducing content, taking div tag where id = top")
print("-"*20)
# ---------------

reduced_content_2 = reduced_content_1.find(id="top")
print(reduced_content_2)

print("#"*40, end="\n\n")
###########################

print("Task-3. Get top menu: Step-3")
print("Reducing content, taking ul tag present in nav tag")
print("-"*20)
# ---------------

reduced_content_3 = reduced_content_2.nav.ul
print(reduced_content_3)

print("#"*40, end="\n\n")
###########################

print("Task-3. Get top menu: Step-4")
print("Find all li tags within ul tag")
print("-"*20)
# ---------------

all_li_tags = reduced_content_3.find_all("li")
print(all_li_tags)

print("#"*40, end="\n\n")
###########################

print("Task-3. Get top menu: Step-5")
print("Getting all menu items")
print("-"*20)
# ---------------

final_top_menu_items = []
for each_li_tag in all_li_tags:
    menu_item = each_li_tag.a.text
    final_top_menu_items.append(menu_item)

print("final_top_menu_items:", final_top_menu_items, end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Task-4. Get all paragraphs: Step-1")
print("Getting all paragraphs tags")
print("-"*20)
# ---------------

all_p_tags = soup.find_all("p")
print(all_p_tags)

print("#"*40, end="\n\n")
###########################

print("Task-4. Get all paragraphs: Step-2")
print("Getting all paragraphs tags text")
print("This time using one liner using list comprehension")
print("-"*20)
# ---------------

final_all_paragraphs = [each_p_tag.text for each_p_tag in all_p_tags]
print("final_all_paragraphs:", final_all_paragraphs, end="\n\n")

# How it will work?
# 1st, it will startswith for-loop
# then
# every iteration, statement provided left to for-loop will be executed
# then
# result will be added to new list

print("#"*40, end="\n\n")
###########################
print("Task-5. Get all urls: Step-1")
print("Getting all anchor tags")
print("-"*20)
# ---------------

all_a_tags = soup.find_all("a")
print(all_a_tags)

print("#"*40, end="\n\n")
###########################

print("Task-5. Get all urls: Step-2")
print("Getting href attribute values")
print("-"*20)
# ---------------

all_urls = [each_a_tag.get("href") for each_a_tag in all_a_tags]
print("all_urls:", all_urls, end="\n\n")

print("#"*40, end="\n\n")
###########################

print("Task-5. Get all urls: Step-3")
print("Getting urls which is starting with http")
print("-"*20)
# ---------------

final_all_urls = [each_url     for each_url in all_urls    if each_url.startswith("http")]
print("final_all_urls:", final_all_urls, end="\n\n")

# How it will work?
# 1st, it will startswith for-loop
# then
# every iteration, it will check right side condition
# if condition True
#   then execute statement provided left to for-loop
# if condition False
#   then goto next iteration

print("#"*40, end="\n\n")
###########################
print("Keeping in dictionary")
print("-"*20)
# ---------------

my_dictionary = {
    "Title": final_title_tag_text,
    "First_Paragraph": final_first_paragraph,
    "Top_Menu": final_top_menu_items,
    "All_Paragraphs": final_all_paragraphs,
    "All_Urls": final_all_urls
}
print(my_dictionary)

print("#"*40, end="\n\n")
###########################

print("Write to web_scraping.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="web_scraping.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle)

my_json_file_handle.close()

print("Created 'web_scraping.json', Please check")

print("#"*40, end="\n\n")
###########################