a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))
max=a
if b>max:
    b=max
    print("B is maximum number.")
    
elif c>max:
    c=max
    print("C is maximum number.")
else:
    print("A is maximum number.")