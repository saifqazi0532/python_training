"""
From the given string,

Extract
IP
DATE
PICS
URL

Expected Output:
123.123.123.123
26/Apr/2000
wpaper.gif
http://www.jafsoft.com/asctortf/
"""
print("input_data:")
print("-"*20)
# ---------------

input_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
print(input_data)

print("#"*40, end="\n\n")
###########################

print("type of input_data:")
print("-"*20)
# ---------------

input_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'
print(type(input_data))

print("#"*40, end="\n\n")
###########################

print("Extract PICS 1-way")
print("-"*20)
# ---------------

input_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'

start_index = input_data.find("/pics/")
start_index = start_index + 6

# 1-way
end_index = input_data.find(" ", start_index) # find SPACE
# 2-way
end_index = input_data.find("HTTP")
end_index = end_index - 1

img = input_data[start_index:end_index]
print(img)

print("#"*40, end="\n\n")
###########################

print("Extract PICS 2-way")
print("-"*20)
# ---------------

input_data = '123.123.123.123 - - [26/Apr/2000:00:23:48 -0400] "GET /pics/wpaper.gif HTTP/1.0" 200 6248 "http://www.jafsoft.com/asctortf/" "Mozilla/4.05 (Macintosh; I; PPC)"'

sp = input_data.split()
print(sp)

raw_img = sp[6] # '/pics/wpaper.gif'
print("raw_img:", raw_img, end="\n\n")

# 1-way to remove '/pics/' from '/pics/wpaper.gif'
img_1 = raw_img[6:] # if no end index means, till the end

# 2-way to remove '/pics/' from '/pics/wpaper.gif'
img_2 = raw_img.removeprefix("/pics/")

# 3-way to remove '/pics/' from '/pics/wpaper.gif'
raw_img_sp = raw_img.split("/")
print("raw_img_sp:", raw_img_sp)
img_3 = raw_img_sp[2] # using positive index of last value
img_4 = raw_img_sp[-1] # using negative index of last value

print(img_1, img_2, img_3, img_4, sep="\n")

print("#"*40, end="\n\n")
###########################
