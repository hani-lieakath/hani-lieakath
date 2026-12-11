subjects = ["Python", "Maths", "DBMS", "OS", "English"]
marks_list = []
total = 0
passed = 0

for subject in subjects:
    marks = int(input(f"Enter marks in {subject}: "))
    total = total + marks
    marks_list.append(marks)
    if marks >= 40:
        passed = passed + 1
        print(f"{subject} : Pass")
    else:
        print(f"{subject} : Fail")

average = total / len(subjects)

print("\nTotal marks:", total)
print("Average:", average)
print("Highest:", max(marks_list), " Lowest:", min(marks_list))

print("\nMarks chart (one * = 10 marks):")
for i in range(len(subjects)):
    print(f"{subjects[i]:<10}{'*' * (marks_list[i] // 10)}")

if passed == len(subjects):
    print("\nResult: PASS")
else:
    print("\nResult: FAIL")
