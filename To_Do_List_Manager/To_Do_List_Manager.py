tasks = {}

open("tasks.txt","a").close()

with open("tasks.txt","r") as file:
    for line in file:
        line = line.strip()
        task, status = line.split(":")

        if status == "True":
            status = True
        else:
            status = False

        tasks[task] = status
  
def save_tasks():
    file = open("tasks.txt","w")
    for task, status in tasks.items():
        file.write(f"{task}:{status}\n")
    file.close()

while True:
    print("1. Add Tasks ") 
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. delete task")
    choice = int(input("Enter ur choice : "))
      
    if choice == 1:
        task = input("Enter ur Task : ")
        status = False
        tasks[task] = status
        save_tasks()
    elif choice == 2:
        for i,(task,status) in enumerate(tasks.items(), start=1):
            if status == True:
                print(f"{i}.[✓] {task}")
            else:
                print(f"{i}.[ ] {task}") 
    elif choice == 3:
        task_number = int(input("Enter ur task number : "))
        found = False

        for i,(task,status) in enumerate(tasks.items(), start=1):
            if task_number == i:
                tasks[task] = True
                found = True
                print("Task completed!")
                save_tasks()

        if found == False:
            print("Task not found")

    elif choice == 4:
        task_number = int(input("Enter ur task number to delete : "))
        found = False
        task_to_delete = None

        for i,(task,status) in enumerate(tasks.items(),start=1):
            if task_number == i:
                task_to_delete = task
                found = True

        if found == True:
            del tasks[task_to_delete]
            print("Task deleted!")
            save_tasks()
        else:
            print("Task not found")
    elif choice == 5:
        print("Good bye!")
        break
    else:
        print("Invalid choice!")
        