#• Write a Python program to merge two lists into one dictionary using a loop.
my_dic = {}
key = ["name" , "age ", "city"]
value = ["yuvraj ",21,"gir somnath"]

for i in range(len(key)):
    my_dic[key[i]] = value[i]
print(my_dic)