# Simple To-Do List Manager

tasks = []  # List to store tasks

print("=== To-Do List Manager ===")
print("Options: add | complete | remove | view | exit")

while True:
    choice = input("\nEnter your choice: ").lower()

    # Add a new task
    if choice == "add":
        task = input("Enter task to add: ").strip()
        if not task:
            print("Task cannot be empty!")
        else:
            tasks.append({"task": task, "completed": False})
            print(f"'{task}' has been added to your to-do list.")

    # Mark a task as completed
    elif choice == "complete":
        if not tasks:
            print("No tasks to complete!")
            continue
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, start=1):
            status = "✅" if t["completed"] else "❌"
            print(f"{i}. {t['task']} [{status}]")
        try:
            num = int(input("Enter the task number to mark as completed: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]["completed"] = True
                print(f"Task '{tasks[num - 1]['task']}' marked as completed.")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

    # Remove a task
    elif choice == "remove":
        if not tasks:
            print("No tasks to remove!")
            continue
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t['task']}")
        try:
            num = int(input("Enter the task number to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Task '{removed['task']}' removed from the list.")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

    # View all pending tasks
    elif choice == "view":
        pending = [t for t in tasks if not t["completed"]]
        if not pending:
            print("No pending tasks! 🎉")
        else:
            print("\n--- Pending Tasks ---")
            for i, t in enumerate(pending, start=1):
                print(f"{i}. {t['task']}")

    # Exit program
    elif choice == "exit":
        print("Exiting To-Do List Manager... Goodbye!")
        break

    else:
        print("Invalid choice! Please choose add, complete, remove, view, or exit.")
