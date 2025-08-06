
TODO_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from the file into a list."""
    try:
        with open(TODO_FILE, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        tasks = []
    return tasks

def save_tasks(tasks):
    """Save the list of tasks to the file."""
    with open(TODO_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def add_task():
    task = input("Enter the new task: ").strip()
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print(f" Task added: {task}")

def remove_task():
    tasks = load_tasks()
    if not tasks:
        print(" No tasks to remove.")
        return
    view_tasks()
    try:
        index = int(input("Enter task number to remove: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            save_tasks(tasks)
            print(f" Removed: {removed}")
        else:
            print(" Invalid task number.")
    except ValueError:
        print(" Please enter a valid number.")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print(" No tasks found.")
    else:
        print("\n Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print()

def menu():
    print("\n====== To-Do List Menu ======")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Exit")

def main():
    while True:
        menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            print(" Goodbye!")
            break
        else:
            print(" Invalid option. Please choose between 1 and 4.")

main()
