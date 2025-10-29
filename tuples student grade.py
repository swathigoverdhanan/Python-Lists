# Student Grades using Tuples

print("=== Student Grades Tracker (Using Tuples) ===\n")

# Step 1: Create tuples for student names and grades
student_names = ("Riya", "Arjun", "Meera", "Dev", "Sneha")
student_grades = (85, 90, 78, 92, 88)

while True:
    print("\nOptions:")
    print("1. View all student grades")
    print("2. Get highest, lowest, and average grade")
    print("3. Access a student’s grade by index")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    # 1. View all student grades
    if choice == "1":
        print("\n--- Student Grades ---")
        for i in range(len(student_names)):
            print(f"{i}. {student_names[i]} - {student_grades[i]}")

    # 2. Tuple functions: max(), min(), sum(), len()
    elif choice == "2":
        highest = max(student_grades)
        lowest = min(student_grades)
        average = sum(student_grades) / len(student_grades)
        print("\n--- Grade Summary ---")
        print(f"Highest Grade: {highest}")
        print(f"Lowest Grade: {lowest}")
        print(f"Average Grade: {average:.2f}")

    # 3. Access grade by index
    elif choice == "3":
        try:
            index = int(input("Enter student index (0–4): "))
            print(f"{student_names[index]}'s Grade: {student_grades[index]}")
        except IndexError:
            print("Invalid index! Please enter a number between 0 and 4.")
        except ValueError:
            print("Please enter a valid number!")

    # 4. Exit program
    elif choice == "4":
        print("Exiting Student Grades Tracker... Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")
