print("Welcome to To-Do app")
task = []
try:
    with open("task.txt", "r") as f:
        for line in f:
            task.append(line.strip())
except FileNotFoundError:
    pass
def save_task():
    with open("task.txt" , "w") as f:
        for t in task:
            f.write(t + "\n")
while True:
    print(" 1. Add task \n 2. View task \n 3. delete task \n 4. mark complete \n 5. Edit task \n 6. clear all tasks \n 7. exit ")
    choice = input("Enter your choice: ")

    if choice == "1":
        print("you choose add a task")
        new_task = input("enter your task: ")
        task.append(new_task + " - False")
        save_task()
        print("task added")
    elif choice == "2":
        print("you choose to view the task ")

        if len(task) == 0:
            print("no task available")
        else:     
            for i in range(len(task)):
                 print(i + 1,task[i])
    elif choice == "3":
        print("you choose to delete a task")
        if len(task) == 0:
            print("no task to delete")
        else:
            for i in range(len(task)):
                print(i + 1 , task[i])
            try: 
              num = int(input("enter task number to delete: "))
            except ValueError:
                print("please add a valid number")
                continue
            if num>= 1 and num <= len(task):
                task.pop(num-1)
                save_task()
                print("task deleted")
            else: 
                print("invalid number")
    elif choice == "4":
        print("you choose to mark complete")

        if len(task) == 0:
           print("no task to mark as complete")
        else:
            for i in range(len(task)):
                print( i + 1, task[i])
            try: 
              num = int(input("enter task number to mark as complete: "))
            except ValueError:
                print("please add a valid number")
                continue
            if num>= 1 and num <= len(task):
                task[num - 1] = task[num -1].replace("False" , "True")
                save_task()
                print("task mark as completed")
            else:
                print("invalid number")

    elif choice == "5":
        print("you choose to edit a task")

        if len(task) == 0:
           print("no task to edit")
        else:
            for i in range(len(task)):
                print( i + 1, task[i])
        try: 
              num = int(input("enter task number to edit: "))
        except ValueError:
                print("please add a valid number")
                continue
        if num>= 1 and num <= len(task):
            new_task = input("enter new task:")
            old_task = task[num - 1]
            parts = old_task.split("-")
            task[num - 1] = new_task + " - " + parts[1]
            save_task()
            print("task edited")
        else:
            print("no task to edit")
            continue
    elif choice == "6":
        print("Are you sure to clear all task \n yes \n no")
        choose = input("enter yes or no :")
        if choose == "yes":
            task.clear()
            save_task()
            print("All task are deleted")
        elif choose == "no":
            print("no task is deleted")
    elif choice == "7":
        print("exit")
        save_task()
        break
    else:
         print("invalid choice")