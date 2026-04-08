# Imports
import os, sys, json, time

# Functions
def signature(): # Display a signature banner when the program starts
    print(r"""
 __  __                         __  __                       
|  \/  | __ _ _ __ ___ ___  ___|  \/  | ___  _ __   ___  __ _ 
| |\/| |/ _` | '__/ __/ _ \/ __| |\/| |/ _ \| '_ \ / _ \/ _` |
| |  | | (_| | | | (_| (_) \__ \ |  | | (_) | | | |  __/ (_| |
|_|  |_|\__,_|_|  \___\___/|___/_|  |_|\___/|_| |_|\___|\__,_|

                    Marcos Monea
""")

def clear(): # Clear the console screen
    os.system("cls" if os.name == "nt" else "clear")

def add_task(task_name, status=False): # Add task to data.json
    tasks = []
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        pass  # tasks already [] for new file
    
    task_id = str(len(tasks) + 1).zfill(3)

    new_task = {
        "id": task_id,
        "name": task_name,
        "status": status
    }

    tasks.append(new_task)

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)
    
    print(f"Task '{task_name}' added successfully with ID {task_id}.")
    time.sleep(2)
    clear()


def list_tasks(): # List all tasks in data.json
    clear()
    signature()
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
            if not tasks:
                print("No tasks found.")
                return
            for task in tasks:
                status = "Done" if task["status"] else "Pending"
                print(f"{task['id']}. {task['name']} - {status}")
    except FileNotFoundError:
        print("No tasks found.")


def mark_done(task_id): # Mark task as done in data.json
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
        
        for task in tasks:
            if task["id"] == task_id:
                task["status"] = True
                break
        else:
            print(f"Task with ID {task_id} not found.")
            return
        
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4)
        
        print(f"Task with ID {task_id} marked as done.")
    except FileNotFoundError:
        print("No tasks found.")
    clear()

def delete_task(task_id): # Delete task from data.json
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
        
        tasks = [task for task in tasks if task["id"] != task_id]
        
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4)
        
        print(f"Task with ID {task_id} deleted.")
    except FileNotFoundError:
        print("No tasks found.")


def main(): # Main menu loop
    while True:
        signature()
        print("Welcome to the To-Do List App!")
        print("\nMenu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            task_name = input("Enter task name: ")
            add_task(task_name)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            task_id = input("Enter task ID to mark as done: ")
            mark_done(task_id)
        elif choice == "4":
            task_id = input("Enter task ID to delete: ")
            delete_task(task_id)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Main
if __name__ == "__main__":
    clear()
    main()