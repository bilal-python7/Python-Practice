choice=int(input("Enter the choice of the man::"))
radius=int(input("Enter the radius:"))
if choice==1:
    area=radius*radius*3.14
    print("The area is",area)
elif choice==2:
    circumference=2*3.14*radius
    print("The circumferece is:",circumference)
else :
    print("Invalid")
