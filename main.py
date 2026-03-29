import os

FILE = "tasks.txt"


def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return [line.strip() for line in f.readlines()]


def save_tasks(tasks):
    with open(FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")


def show_tasks(tasks):
    if not tasks:
        print("No tasks found!")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


def add_task(tasks):
    task = input("Enter new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print(f"Task '{task}' added successfully ✅")
    else:
        print("Task cannot be empty ❌")


def delete_task(tasks):
    if not tasks:
        print("No tasks to delete!")
        return

    show_tasks(tasks)

    try:
        num = int(input("Enter task number to delete: "))

        if 0 < num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Task '{removed}' deleted successfully ✅")
        else:
            print("Invalid task number ❌")

    except ValueError:
        print("Please enter a valid number ❌")


def main():
    tasks = load_tasks()

    while True:
        print("\n====== TO-DO LIST MENU ======")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice! ❌")


if __name__ == "__main__":
    main()