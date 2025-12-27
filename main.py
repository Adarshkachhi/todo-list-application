tasks = []
print("welcome to your task manager!")
while True:
    print("1. add task : ")
    print("2. view task : ")
    print("3. delete task")
    print("4. exit : ")


    choice = int(input("Enter youe choice. (1-4)"))

    if choice == 1:
        task = input("enetr yore task : ")
        tasks.append(task)
        print("task add successfully!")
            
    elif choice == 2:
        if not tasks:
            print("no task yet!")
        
        else:
            print("your tasks ;-")
            for i, task in enumerate(tasks,start = 1):
                  print(f"{i}. {task}")
        
    elif choice == 3:
        if not tasks:
            print("no task yet!")
        
        else:
            print("your tasks ;-")
            for i, task in enumerate(tasks,start = 1):
                  print(f"{i}. {task}")
            task_num = int(input("enter your task number to  delete : "))
            if 1 <= task_num <= len(tasks):
                remove_task = tasks.pop(task_num - 1)
                print(f"task '{remove_task}' deleted successfully!")
            else:
                print("invalid task number")

    elif choice == 4:
        print("Exit......")
        break
    
    else:
        print("invalid choice!")