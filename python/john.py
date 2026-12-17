name = "John"
name_list = list(name)
buffer = name_list[1]
name_list[1] = name_list[2]
name_list[2] = buffer
print("".join(name_list))