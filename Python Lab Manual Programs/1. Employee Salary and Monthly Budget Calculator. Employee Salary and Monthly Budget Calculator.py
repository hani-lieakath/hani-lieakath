name=input("Enter Employee Name = ")
id=input("Enter Employee ID = ")
basic=int(input("Enter basic salary = "))
hra=int(input("Enter HRA = "))
travel=int(input("Enter travel allowance = "))
pf=int(input("Enter PF deduction = "))

basic=float(basic)
hra=float(hra)
travel=float(travel)
pf=float(pf)

allowances=hra+travel
gross=basic+allowances
net=gross-pf

print("\n -----EMPLOYEE SALARY SLIP-----")
print(f"Employee = {name}")
print(f"Employee ID = {id}")
print(f"Basic salary = Rs.{basic}")
print(f"Total allowances = Rs.{allowances}")
print(f"Gross salary = Rs.{gross}")
print(f"PF Deduction = Rs.{pf}")
print(f"Net salary = Rs.{net}")