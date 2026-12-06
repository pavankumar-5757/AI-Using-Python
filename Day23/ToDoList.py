import json

tasks = []
status = {}

data = {
    "tasks" : tasks,
    "status" : status
}

def save_tasks():
    data = {
        "tasks" : tasks,
        "status" : status
    }
    with open("d:/Python/Day23/tasks.json", "w") as file:
        json.dump(data, file, indent = 4)

def load_tasks():
    global tasks, status
    try:
        with open("d:/Python/Day23/tasks.json", "r") as file:
            data = json.load(file)
        tasks = data["tasks"]
        status = data["status"]
    except FileNotFoundError:
        tasks = []
        status = []
    except (json.JSONDecodeError, KeyError, TypeError):
        tasks = []
        status = {}
        print("Could load saved tasks. Starting with empty list")

def add_task(task):
    if task in tasks:
        print("Task already exists")
        return

    status[task] = "Ongoing"
    tasks.append(task)
    save_tasks()

def show_tasks():
    if len(tasks) == 0:
        print("No tasks available")
        return
    print("===== YOUR TASKS =====")
    i = 1
    for task in tasks:
        print(i, ". ", task, " - ", status[task])
        i += 1

def update_task_status(num):
    status[tasks[num - 1]] = "Completed"
    save_tasks()

def delete_task(num):
    task = tasks[num - 1]
    tasks.remove(task)
    del status[task]
    save_tasks()

load_tasks()

while True:
    print("\n\n========== TO DO LIST ==========")
    print("1. Add a new task")
    print("2. Show tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Exit")
    try:
        ch = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number")
        continue
    
    if ch == 1:
        task = input("Enter the new task: ")
        add_task(task)
    elif ch == 2:
        show_tasks()
    elif ch == 3:
        if len(tasks) == 0:
            print("No tasks available")
            continue
        show_tasks()
        num = int(input("Enter the task number of the task to be updated: "))
        if num >= 1 and num <= len(tasks):
            update_task_status(num)
            print("Task Updated Successfully")
        else:
            print("Invalid task number")
    elif ch == 4:
        if len(tasks) == 0:
            print("No tasks available")
            continue
        show_tasks()
        try:
            num = int(input("Enter the task number of the task to be deleted: "))
        except ValueError:
            print("Please enter a valid task number")
            continue
        if num >= 1 and num <= len(tasks):
            delete_task(num)
            print("Task deleted successfully")
        else:
            print("Invalid task number")
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice... Please try again")