def load_tasks():
    """Read saved tasks from tasks.txt."""
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Save tasks to tasks.txt."""
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\\n")


def show_tasks(tasks):
    if not tasks:
        print("\\nYour to-do list is empty.")
        return

    print("\\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def main():
    tasks = load_tasks()

    while True:
        print("\\n===== MINI TO-DO LIST =====")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Delete a task")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            task = input("Enter your new task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("Task added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "3":
            show_tasks(tasks)
            if tasks:
                try:
                    number = int(input("Enter the task number to delete: "))
                    if 1 <= number <= len(tasks):
                        removed_task = tasks.pop(number - 1)
                        save_tasks(tasks)
                        print(f"Deleted: {removed_task}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
