age=int(input("Age: "))
salary=int(input("Monthly Salary: "))
score=int(input("Credit score(300-900): "))

if age<21 or age>60:
    print("Not eligible: Age criteria")
elif salary<20000:
    print("Not eligible: Low income")
elif score>=750:
    print("Approved: Gold Loan, 8% interest")
elif score>=650:
    print("Approved: Silver loan, 11% interest")
else:
    print("Rejected: Poor credit score")