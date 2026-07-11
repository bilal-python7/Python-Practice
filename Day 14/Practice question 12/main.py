units=int(input("Enter the units that you cn be consumed:"))
if units>500:
    units=units*7
elif units>=300 and units<=500:
    units=units*5
else:
    units=units*3
bill=units+150
if(bill>=2000):
    bill=bill+(bill*5/100)
print("Your total bill Are:",bill)


