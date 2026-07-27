tasks = []

def add_task():
    description = input("Enter task: ").strip()
    if description == "":
        print("Task cannot be empty. Nothing was added.")
        return
    tasks.append(description)
    print(f'Task added: "{description}"')

def view_tasks():
    if len(tasks) == 0:
        print("Your to-do list is empty. Add a task to get started!")
        return
    print("Your Tasks:")
    for i in range(len(tasks)):
        print(f"  {i + 1}. {tasks[i]}")

def delete_task():
    if len(tasks) == 0:
        print("There are no tasks to delete.")
        return
    view_tasks()
    try:
        task_number = int(input("Enter task number to delete: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    if task_number < 1 or task_number > len(tasks):
        print(f"Error: Task number must be between 1 and {len(tasks)}.")
        return
    removed = tasks.pop(task_number - 1)
    print(f'Task "{removed}" has been removed.')

def show_menu():
    print()
    print("============================")
    print("      TO-DO LIST MENU")
    print("============================")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Quit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ").strip()
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
