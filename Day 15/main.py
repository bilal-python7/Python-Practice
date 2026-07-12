print("\n--------------The Topic about match case satement--------------- ")
print("____________________________________________________________________\n")
print("Write a program that take two numbers user input and make a calculater by using match case statement")
Num1=int(input("Enter the first number from user:"))
Num2=int(input("Enter the second number from user:"))
print("\n Select operation you can perform")
print("1.For Addition")
print("2.For Subtraction")
print("3.For Multiplication")
print("4.For Division")
print("________________________________________________________________________")
choice=int(input("Select one operation between 1-4 "))
match choice:
    case 1:
        print("The sum of two numbers are:",Num1+Num2)
    case 2:
        print("The subtraction of two numbers are:",Num1-Num2)
    case 3:
        print("The multiplication of two numbers are:",Num1*Num2)
    case 4:
        if Num2!=0:
            print("The division of two numbers are:",Num1/Num2)
        else:
            print("Inavalid operation")
    case _:
        print("Invalid choice.")
    
#Its output are
''''--------------The Topic about match case satement--------------- 
____________________________________________________________________

Write a program that take two numbers user input and make a calculater by using match case statement
Enter the first number from user:4
Enter the second number from user:7

 Select operation you can perform
1.For Addition
2.For Subtraction
3.For Multiplication
4.For Division
________________________________________________________________________
Select one operation between 1-4 2
The subtraction of two numbers are: -3
'''
print("\t\n~~~~~~~~~~~~~~~Next program~~~~~~~~~~~~~~~~~~")
print("___________________EXAMPLE 2______________________")
print("Write a program that input from the user and perfrom operation on numbers of weeks")
print("~~~~~~~~~~~~~~~~~Know Start our Program~~~~~~~~~~~~~~~~~~~~~~")
day=int(input("Enter a day between 1-7:"))
match day:
    case 1:
        print("Print Monday")
    case 2:
        print("Print Tuesday")
    case 3:
        print("Print Wednesday")
    case 4:
        print("Print Thursday")
    case 5:
        print("Print Friday")
    case 6:
        print("Print Saturday")
    case 7:
        print("Print Sunday")
    case _:
        print("Invalid Choice!")

#Its output are
"""~~~~~~~~~~~~~~~Next program~~~~~~~~~~~~~~~~~~
___________________EXAMPLE 2______________________
Write a program that input from the user and perfrom operation on numbers of weeks
~~~~~~~~~~~~~~~~~Know Start our Program~~~~~~~~~~~~~~~~~~~~~~
Enter a day between 1-7:6
Print Saturday"""
print("\t\n~~~~~~~~~~~~~~~~~Next Program~~~~~~~~~~~~~~~")
print("_______________EXAMPLE 3__________________")
print("-----------------------------------------------------")
print("Write a program that input from the user in the type of character and display its vowel or consonent")
print("~~~~~~~~~~~~~~~Start Our Program~~~~~~~~~~~~~~~~")
char=input("Enter the character from the user")
match char:
    case "a"| "e"|"i"|"o"|"u":
        print("Character Are Vowel.")
    case "A"|"E"|"I"|"O"|"U":
        print("Character Are Vowel.")
    case _:
        print("Character are Consonent.")
#Its output are
"""~~~~~~~~~~~~~~~~~Next Program~~~~~~~~~~~~~~~
_______________EXAMPLE 3__________________
-----------------------------------------------------
Write a program that input from the user in the type of character and display its vowel or consonent
~~~~~~~~~~~~~~~Start Our Program~~~~~~~~~~~~~~~~
Enter the character from the userA
Character Are Vowel."""

print("\t\n~~~~~~~~~~~~~~~~:Next Program:~~~~~~~~~~~~~~~~")
print("_____________Example 4_______________")
print("--------------------------------------------------------")
print("Write a program that input two number from user are and perform mathematical operatopn on the basis of operator usage.")
print("~~~~~~~~~~~~~~~Start our Program~~~~~~~~~~~~~~")
a=int(input("Enter your first number:"))
b=int(input("Enter the second number:"))
op=input("Enter an operator between +,-,*,/,%")
match op:
    case '+':
        print("The addition of two numbers are",a,b,a+b)
    case '-':
        print("The subtraction of two numbers are",a,b,a-b)
    case '*':
        print("The multiplication of two numbers are ",a,b,a*b)
    case '/':
        if b!=0:
            print("The division of two numbers are ",a,b,a/b)
        else:
            print("Invalid Operation")
    case '%':
        print("The remainder of two numbers are ",a,b,a%b)
    case _:
        print("Inalid input")
