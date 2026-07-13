print("\n\t Topic about For Loop And I acn sle many type of example in This day.")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("-----------------------Example#1----------------------------")
print("Write a program that displays even numbers between 1 and 100 using for loop.")
print("***********************Lets Know start*********************")
for i in range(1,100):
    if i%2==0:
       print("The even numbers are",i)
print("______________________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~Neaxt Program~~~~~~~~~~~~~~~~~~~~~~~")
print("----------------------Example#2--------------------")
print("Write a program to display counting from 10 to 1 using for loop.")
print("***********************Lets Know start********************")
for i in range(10,0,-1):
    print("The numbers are",i)
print("___________________________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~Next Program~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("----------------------Example#3----------------------")
print("Write a program to display alphabet A to Z by using for loop.")
print("**********************Lets Know Start**********************")
alphabets="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for letters in alphabets:
    print(letters)
print("_____________________________________________________________________________________________________")
print("~~~~~~~~~~~~~~~~~~~~~~~Next Program~~~~~~~~~~~~~~~~~~~~~~~")
print("-----------------------Example#4-----------------------")
print("Write a program that display first ten numbers and their average by using for loop.")
sum=0
for i in range(1,10):
    print(i)
    sum=sum+i
    average=sum/10
    print(sum,average)
