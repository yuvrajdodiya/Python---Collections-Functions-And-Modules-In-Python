#• Write a Python program to create a calculator using functions.
def add(num1,num2):
    return num1 + num2 
def multi(num1,num2 ):
    return num1* num2
def sub(num1,num2):
    return num1 - num2 
def div(num1,num2 ):
    return num1 - num2 
def mod(num1,num2 ):
    return num1%num2 

num1 =  int(input("Enter a Numbre1 :"))
num2 = int(input("Enter a Number2 :"))

print("select opstions : ")
print("1.addtion ")
print("2.subtraction :")
print("3.maltiplication ")
print("4.divtion ")
print("5.modual ")

choice = int(input("Enter a choice : "))

if choice ==1:
    print(add(num1,num2))
elif choice==2:
    print(multi(num1,num2))
elif choice==3:
    print(sub(num1,num2))
elif choice==4:
    print(div(num1,num2))
elif choice==5:
    print(mod(num1,num2))
else:
    print("Invalid input !!!!!")
        
    
