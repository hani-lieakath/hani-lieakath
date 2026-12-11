names = input("Enter Coding Club members (comma separated): ").split(", ")
coding_club = set(names)

names = input("Enter Robotics Club members (comma separated): ").split(", ")
robotics_club = set(names)

print("\nCoding Club:", sorted(coding_club))
print("Robotics Club:", sorted(robotics_club))

new_member = input("Enter a new member for Coding Club: ")
coding_club.add(new_member)

left_member = input("Enter a member to remove from Robotics Club: ")
robotics_club.discard(left_member)

print("\nMembers of either club:", sorted(coding_club | robotics_club))
print("Members of both clubs:", sorted(coding_club & robotics_club))
print("Only in Coding Club:", sorted(coding_club - robotics_club))
print("In exactly one club:", sorted(coding_club ^ robotics_club))

student = input("\nEnter a student name to check: ")
if student in coding_club and student in robotics_club:
    print(f"{student} is a member of both clubs")
elif student in coding_club:
    print(f"{student} is a member of Coding Club only")
elif student in robotics_club:
    print(f"{student} is a member of Robotics Club only")
else:
    print(f"{student} is not a member of any club")

print("\nCoding Club members:", len(coding_club))
print("Robotics Club members:", len(robotics_club))