

import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if none exist."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            print("Could not read existing task file. Starting fresh.")
            return []
    return []


def save_tasks(tasks):
    """Save the current list of tasks to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def view_tasks(tasks):
    print("\nYour Tasks")
    print("-" * 30)
    if not tasks:
        print("No tasks yet. Add one!")
    else:
        for i, task in enumerate(tasks, start=1):
            status = "" if task["done"] else ""
            print(f"{i}. {status} {task['title']}")
    print("-" * 30)


def add_task(tasks):
    title = input("Enter task description: ").strip()
    if not title:
        print("  Task cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f" Added: '{title}'")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    choice = input("Enter the task number to delete: ").strip()
    if not choice.isdigit():
        print("Please enter a valid number.")
        return
    index = int(choice) - 1
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Deleted: '{removed['title']}'")
    else:
        print("No task with that number.")


def mark_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    choice = input("Enter the task number to mark as done: ").strip()
    if not choice.isdigit():
        print("Please enter a valid number.")
        return
    index = int(choice) - 1
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
        print(f"Marked done: '{tasks[index]['title']}'")
    else:
        print("No task with that number.")


def main():
    tasks = load_tasks()
    menu = """
==============================
       TO-DO LIST MANAGER
==============================
1. View tasks
2. Add task
3. Delete task
4. Mark task as done
5. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
