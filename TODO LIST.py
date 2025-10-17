sanam_tasks = []

def sanam_view_tasks():
    if not sanam_tasks:
        print("\nNo Tasks available:\n")
    else:
        print("\nYour Tasks:")
        for sanam_task_no, sanam_task in enumerate(sanam_tasks, 1):
            print(f"{sanam_task_no}. {sanam_task}")
        print()

def sanam_add_task():
    sanam_task = input("Enter new task: ")
    sanam_tasks.append(sanam_task)
    print("Task added successfully!")

def sanam_update_task():
    sanam_view_tasks()
    if not sanam_tasks:
        return
    try:
        sanam_task_no = int(input("Enter task number to update: "))
        if 1 <= sanam_task_no <= len(sanam_tasks):
            sanam_new_task = input("Enter updated task: ")
            sanam_tasks[sanam_task_no - 1] = sanam_new_task
            print("Task updated successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def sanam_delete_task():
    sanam_view_tasks()
    if not sanam_tasks:
        return
    try:
        sanam_task_no = int(input("Enter task number to delete: "))
        if 1 <= sanam_task_no <= len(sanam_tasks):
            sanam_removed = sanam_tasks.pop(sanam_task_no - 1)
            print(f"Task '{sanam_removed}' deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def sanam_main():
    while True:
        print("\nTodo List  (Sanam)")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        sanam_choice = input("Enter your choice: ")

        if sanam_choice == "1":
            sanam_view_tasks()
        elif sanam_choice == "2":
            sanam_add_task()
        elif sanam_choice == "3":
            sanam_update_task()
        elif sanam_choice == "4":
            sanam_delete_task()
        elif sanam_choice == "5":
            print("Goodbye Sanam!")
            break
        else:
            print("Invalid choice. Please try again.")

sanam_main()