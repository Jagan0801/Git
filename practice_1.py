name=input("Enter your Name:")
age=int(input("Enter Your Age:"))
print("the person name is:",name)
print("the person age is:",age)
 
a=int(input("Enter a number A: "))
b=int(input("Enter a number B: "))

print(a+b)

a=int(input("Enter a Number A: "))
b=int(input("Enter a Number B: "))
operation = int(input("Enter a operation to perform 1.addition  2.sub 3.multiplication 4.division"))

if operation==1:
    print(a+b)
elif operation==2:
    print(a-b)
elif operation==3:
    print(a*b)
elif operation==4:
    print(a/b)
else:
    print("Enter a valid Number")
