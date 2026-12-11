name=input("Enter student name: ")
marks=int(input("Enter marks percentage: "))
annual_income=int(input("Enter annual family income: "))

if marks>=90 and annual_income<=200000:
    category="Full Scholarship"
elif marks>=80 and annual_income<=300000:
    category="75% Scholarship"
elif marks>=70 and annual_income<=400000:
    category="50% Scholarship"
elif marks>=60:
    category="Merit Consideration"
else:
    category="Not eligible"

print(f"\nStudent: {name}")
print(f"Scholarship category: {category}")