import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for task_id, task in tasks.items():
            status = "✅" if task["completed"] else "❌"
            print(f"{task_id}. [{status}] {task['description']}")

def add_task(tasks):
    description = input("Enter task description: ")
    task_id = str(max([int(k) for k in tasks.keys()], default=0) + 1)
    tasks[task_id] = {"description": description, "completed": False}
    print("Task added.")

def update_task(tasks):
    task_id = input("Enter task ID to update: ")
    if task_id in tasks:
        new_description = input("Enter new description: ")
        tasks[task_id]["description"] = new_description
        print("Task updated.")
    else:
        print("Task not found.")

def mark_task_completed(tasks):
    task_id = input("Enter task ID to mark as completed: ")
    if task_id in tasks:
        tasks[task_id]["completed"] = True
        print("Task marked as completed.")
    else:
        print("Task not found.")

def delete_task(tasks):
    task_id = input("Enter task ID to delete: ")
    if task_id in tasks:
        del tasks[task_id]
        print("Task deleted.")
    else:
        print("Task not found.")

def main():
    tasks = load_tasks()

    while True:
        print("\nTo-Do List App")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Mark Task as Completed")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            mark_task_completed(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

