marks=int(input("Enter the marks of Student:"))
if marks>=90:
    print("Your grades are A ")
elif marks>=80 and marks<=90 :
    print("Your grade are B")
elif marks>=70 and marks<=80:
    print("Your grade is C")
elif marks>=60 and marks<=70:
    print("Your grade is D")
elif marks>=50 and marks<=60:
    print("Your grade is E")
else:
    print("Your grade is F")