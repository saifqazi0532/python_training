"""
Generator: Whenever we want to use multiple values (list/tuple etc.)
one by one then in that case instead keeping all values
in list/tuple etc. we can create/generate each value on the fly.
which avoids saving all values in list/tuple etc.
"""
print("WITHOUT using generator")
print("-"*20)
# ---------------

def add_port_to_ip_function(ips_list):
    result = []
    for ip in ips_list:
        new_ip = ip + ":8080"
        result.append(new_ip)
    return result

my_ips = ['123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123' ]
ips_with_port = add_port_to_ip_function(my_ips)
print("ips_with_port:", ips_with_port)

for each_ip in ips_with_port:
    print("Each IP:", each_ip)

print("#"*40, end="\n\n")
###########################

# ---------------
# our requirement
# ---------------
# - we want print each ip with port number using for-loop
# - Here, in the above block, 1st we are adding port to each ip
#   and storing in ips_with_port list. which is waste of memory
#   because we are not using all at one. we just need one at a time
#- For this we can use generator, which generate one at a time
###########################

print("USING generator")
print("-"*20)
# ---------------

def add_port_to_ip_generator_function(ips_list):
    for ip in ips_list:
        new_ip = ip + ":8080"
        yield new_ip

my_ips = ['123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123' ]
generator_object = add_port_to_ip_generator_function(my_ips)
print("generator_object:", generator_object, end="\n\n")

for each_ip in generator_object:
    print("Each IP:", each_ip)

print("#"*40, end="\n\n")
###########################
