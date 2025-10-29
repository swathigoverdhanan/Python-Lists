# Student Grade Tracker

print("=== Student Grade Tracker ===")

# Step 1: Create a list of students with their grades
students = [
    ["Riya", 85],
    ["Arjun", 90],
    ["Meera", 78]
]

# Step 2: Display all student details
print("\nCurrent Student List:")
for s in students:
    print(f"Name: {s[0]}, Grade: {s[1]}")

# Step 3: Add a new student
new_name = input("\nEnter new student name: ")
new_grade = int(input("Enter grade: "))
students.append([new_name, new_grade])
print(f"{new_name} added successfully!")

# Step 4: Update a student’s grade
update_name = input("\nEnter student name to update grade: ")
for s in students:
    if s[0].lower() == update_name.lower():
        new_grade = int(input(f"Enter new grade for {s[0]}: "))
        s[1] = new_grade
        print(f"{s[0]}'s grade updated to {new_grade}.")
        break
else:
    print("Student not found!")

# Step 5: Remove a student
remove_name = input("\nEnter student name to remove: ")
for s in students:
    if s[0].lower() == remove_name.lower():
        students.remove(s)
        print(f"{s[0]} removed from the list.")
        break
else:
    print("Student not found!")

# Step 6: Display updated list
print("\n--- Updated Student List ---")
for s in students:
    print(f"Name: {s[0]}, Grade: {s[1]}")
