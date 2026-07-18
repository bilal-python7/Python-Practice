print("\n\t-------------------------While Loop-----------------------------")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#1~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a program to print a pakistan for many times by using while loop")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("_____________________________________________________________________")
a=int(input("Enter a number:"))
b=int(input("Enter a second number "))
while a<b:
    print("Pakistan")
    a=a+1
print("_________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#2~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a program that inputs marks and displays Congraulations! You have passed.If marks is equalor more than 40.")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("_____________________________________________________________________")
marks=int(input("Enter your marks:"))
if marks>=40:
    print("congratulations! you have been passed.")
print("___________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#3~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a progrm that displays counting from 1 to 10 using while loop.")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("___________________________________________________________________")
count=1
while count<=10:
    print(count)
    count=count+1
print("_____________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#3~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a program that displays first five numbers and their sum using while loop")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~")
print("_______________________________________________________________________________")
count=1
sum=0
while count<=5:
    print(count)
    sum=sum+count
    count=count+1
print("Sum=",sum)
print("________________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#4~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a program that display first five numbers and displays there square by using while loop.")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~")
print("_______________________________________________________________________________")
num=1
while num<=5:
    print(num,"\t",num*num)
    num=num+1
    
print("________________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#4~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a program that displays starting number and ending number from the user and display all even numbers in between.")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~")
print("_______________________________________________________________________________")
a=int(input("Enter your starting number:"))
b=int(input("Enter your second number:"))
while a<=b:
    if a%2==0:
      print(a)
    a=a+1
print("________________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~Program#5~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Write a program that input number from user and display the table.")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~Lets start know~~~~~~~~~~~~~~~~~~~~~~~~")
print("_______________________________________________________________________________")
num1=int(input("Enter the number:"))
c=1
while c<=10:
    print(num1,"X",c,"=",num1*c)
    c=c+1