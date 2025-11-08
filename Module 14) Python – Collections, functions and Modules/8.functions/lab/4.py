#Write a Python program to create a lambda function with one expression.
list1 =  [1,2,3,4,5,6,7,8,9,10]
list2 = list(filter(lambda n: n%2,list1))
print(list2) 