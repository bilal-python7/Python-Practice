salary=int(input("Enter the employee salary:"))
Grade=int(input("Enter the grade of employee"))
if Grade>15:
    bonus=salary*50/100
    total_salary=bonus+salary
    print("Your salary after the add of bonus",total_salary )
else:
    bonus=salary*25/100
    total_salary1=salary+bonus
    print("Your total salary after this add bonus ",total_salary1)

