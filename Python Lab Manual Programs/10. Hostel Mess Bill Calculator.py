days = int(input("Enter number of days in the month: "))
rate = float(input("Enter daily mess rate: Rs. "))

present = 0
absent = 0

for day in range(1, days + 1):
    choice = input(f"Day {day} - did the student eat? (y/n): ")
    if choice == 'y':
        present = present + 1
    else:
        absent = absent + 1

bill = present * rate

if absent > 5:
    discount = bill * 0.10
else:
    discount = 0.0

final_amount = bill - discount

print("\nDays present:", present)
print("Days absent:", absent)
print("Total bill: Rs.", bill)
print("Discount: Rs.", discount)
print("Final amount: Rs.", final_amount)