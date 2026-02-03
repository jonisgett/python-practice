import csv

# function to show menu
def show_menu():
        print(f"==================")
        print(f"MENU:")
        print(f"1. View Task List")
        print(f"2. Add Task")
        print(f"3. Delete Task")
        print(f"4. Mark Task Complete")
        print(f"5. Quit")
        print(f"==================")
# function to read task list from our csv
def load_tasks():
    task_list = []
    #let's see if the file exists and if does we can loop through it and add the lines as dictionaries to our list
    try:
        with open('task_list.csv', 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['completed'] == 'False':
                    row['completed'] = False
                elif row['completed'] == 'True':
                    row['completed'] = True
                task_list.append(row)
        return task_list    
    except FileNotFoundError:
        return []
    
# function to write our task list to a task_list.csv
def save_tasks(task_list):
    field_names = ['task', 'completed']
    with open('task_list.csv', 'w') as file:
        writer = csv.DictWriter(file, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(task_list)

# function to view task list
def view_tasks(task_list):
    print("Current Task List:")
    for index, task in enumerate(task_list, start=1):
        my_task = task['task']
        status = "Complete" if task['completed'] else "Incomplete"
        print(f"{index}. {my_task}[{status}]")

def add_task(task_list):
    task_description = input("Enter the name of the task to add: ")
    task_list.append({"task": task_description, "completed": False})
    save_tasks(task_list)
    print(f"Task added: {task_description}")

def delete_task(task_list):
    if len(task_list) == 0:
        print("No items currently in the list!")
        return
    view_tasks(task_list)
    while True:
        delete_input = input("Enter number of task to be deleted: ")
        try:
            user_delete_input = int(delete_input)
            if user_delete_input in range(1, len(task_list)+1):
                break
            else:
                print("Invalid input, the number is higher than number of items in list.")
        except ValueError:
            print("Invalid input, please enter a number of an item in the list.")
    deleted_description = task_list[user_delete_input-1]['task']
    task_list.pop(user_delete_input-1)
    save_tasks(task_list)
    print(f"Task deleted: {deleted_description}")

def mark_completed(task_list):
    if len(task_list) == 0:
        print("There are no current tasks!")
        return
    view_tasks(task_list)
    while True:
        item_update = input("Please enter the number of the task to mark completed: ")
        try:
            user_input_update = int(item_update)
            if user_input_update in range(1, len(task_list)+1):
                break
            else:
                print("Invalid input. Number is higher than the number of items in the list.")
        except ValueError:
            print("Invalid input. Please enter the number of the task to be completed")
    item_updated = task_list[user_input_update-1]['task']
    task_list[user_input_update-1]['completed'] = True
    save_tasks(task_list)
    print(f"Task marked completed: {item_updated}")

def query_user():
    show_menu()
    # ask and collect the user choice
    while True:
        user_choice = input("Please choose a number between 1 and 5.\n")

        #convert into an integer and make sure it's in range
        try:
            choice_num = int(user_choice)
            if choice_num in range(1, 6):
                break
            else:
                print(f"Invalid choice.  Please choose a number between 1 and 5.")
        except ValueError:
            print(f"Invalid Value.  Please choose a number between 1 and 5")
    print_separator()
    return choice_num

def print_separator():
    print("=" * 25)

def main():
    # on start load tasks from disk
    tasks = load_tasks()
    # show the menu and query the user on what they want to do.
    while True:
        choice = query_user()
        if choice == 1:
            view_tasks(tasks)
        elif choice == 2:
            add_task(tasks)
        elif choice == 3:
            delete_task(tasks)
        elif choice == 4:
            mark_completed(tasks)
        elif choice == 5:
            print("Quitting....")
            break
    
if __name__ == "__main__":
    main()

    