# To-do List Management
# Load existing items
# 1. create new item
# 2. list new item
# 3. mark item as complete
# 4. save items

#mapping the program out a little 


import json

file_name = "todo_list.json"

def load_tasks():
    try:
        with open(file_name, "r") as file: #opens the file, creates file object
            return json.load(file) # use json module to load the file as a python dictionary
    except:
        return {"tasks": []} # if something goes wrong with this, itll just return an empty list of tasks.

def save_tasks(tasks):
    try:
        with open(file_name, "w") as file: #opens the file, creates file object
            json.dump(tasks, file) # use json module to load the file as a python dictionary
    except:
        print("Failed to save") # if something goes wrong with this, itll just return an empty list of tasks.


def view_tasks():
    pass

def create_tasks(tasks):
    description = input("Enter thr tssk description: ").strip()
    if description:
        tasks["tasks"].append({"description": description, "complete": False})
        save_tasks(tasks)
        print("Task added.")
    else:
        print("Description cannot be empty.")

def mark_task_complete():
    pass

def main(): # entry point to the code. First thing that starts running. Connects functions above together.
    tasks = load_tasks()
    print(tasks)


    while True: 
        print("\nTo-Do List Manager") # printing out the different operations.
        print("1. View Tasks")
        print("2. Add Tasks")
        print("3. Complete Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1": # user types in a number 1-4 , based on the function they're after
            view_tasks()
        elif choice == "2":
            create_tasks()
        elif choice == "3":
            mark_task_complete()
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Please try again.")

main()
        