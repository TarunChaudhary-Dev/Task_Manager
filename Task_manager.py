task = []

while True:
    
    print("1. Add new task")
    print("2. View all task")
    print("3. Marked Done (delete task)")
    print("4. Stop")
    print("5. clear all tasks")
    select_option = int(input("Enter your choice (1-5): "))
    
    if select_option == 1:
        while True:
            add_task = input("Task name (Add) For main Menu type exit: ")
            if add_task == "exit":
                break
            else:
                task.append(add_task)
                print(f"{add_task} Add successfully")
    elif select_option == 2:
        print(task)
    elif select_option == 3:
        while True:
            remove_task = input("Task name (Remove) For main Menu type exit: ")
            if remove_task == "exit":
                break
            else:
                task.remove(remove_task)
                print(f"{remove_task} remove successfully")
    elif select_option == 4:
        print("Process is stopped")
        break
    elif select_option == 5:
        task.clear()
        print("All task clear")
    else:
        print("Chose a valid option")