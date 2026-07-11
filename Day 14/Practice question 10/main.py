salary=int(input("Enter the salary of employee:"))
if salary>=20000:
    salary=salary-(salary*7/100)
elif salary>=10000:
    salary=salary-1000
else:
    print("Nothing deduct")
print("The net salary are",salary )