marks = {}
i = 1

print("Enter details of four students:")
while i <= 4:
    name = input(f"Student {i} name: ")
    value = int(input("Marks: "))
    marks[name] = value
    i = i + 1

print("Marks dictionary:", marks)

name = input("\nEnter a new student name: ")
marks_value = int(input("Enter marks: "))
marks[name] = marks_value

name = input("Enter a student whose marks are to be updated: ")
new_marks = int(input("Enter new marks: "))
marks[name] = new_marks
print("Dictionary after add and update:", marks)

search = input("\nEnter a student name to search: ")
print(f"Marks of {search} :", marks.get(search, "Student not found"))

removed = input("Enter a student name to remove: ")
print("Removed marks:", marks.pop(removed, "Student not found"))

print("\nNames:", list(marks.keys()))
print("Marks:", list(marks.values()))
print("Items:", list(marks.items()))

topper = max(marks, key=marks.get)
average = sum(marks.values()) / len(marks)

print(f"Topper: {topper} with {marks[topper]} marks")
print("Class average:", average)