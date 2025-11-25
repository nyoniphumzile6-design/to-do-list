tasks = []

while True:
    print("\n=== TO DO LIST ===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        if not tasks:
            print("No tasks available.")
        else:
            for t in tasks:
                print("- " + t)

    elif choice == "2":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added.")

    elif choice == "3":
        task = input("Enter task to remove: ")
        if task in tasks:
            tasks.remove(task)
            print("Task removed.")
        else:
            print("Task not found.")

    elif choice == "4":
        break
    else:
        print("Invalid option.")
