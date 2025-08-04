#task manager
completed_task=[]
tasks=[]  

def add_task():
    task_name=input("Enter The Task:")
    priority=input("Enter priority high/low:")
    due_date=input("Enter due date ( YYYY-MM-DD) :")
    #create dictionary for task
    task={"name":task_name,"priority":priority,"due_date":due_date}
    #append to list
    tasks.append(task)
    print(f"Task {task_name} added successfully!")


def view_tasks():
    #print all tasks
    if not tasks:
        print("No tasks available!")
    else:
        print("\n Active Task:")
        #printing table
       # Header Print Karna
        print(f"{'Task Name':<20} | {'Priority':<10} | {'Due_Date':<12}")
        print("-"*50)
        for task in tasks:
            print(f"{task['name']:<20} | {task['priority']:<10} | {task['due_date']:<12}")
def marked_done():
    view_tasks()
    task_name=input("Enter the task name you want to mark as done:")
    for task in tasks:
        if task['name']==task_name:
            tasks.remove(task)
            completed_task.append(task)
            print(f"Task {task_name} marked as done!")
            break
        else:
            print("Task not found!")

while True:
    print("------- Task Manager-------")
    print("1. Add Task")
    print("2. View Task ")
    print("3. Mark Task as done")
    print("4. Completed task")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        marked_done()
    elif choice =="4":
        if not completed_task:
          print("No completed tasks yet.")
        else:
            print("\nCompleted Tasks:")
            print(f"{'Task Name':<20} | {'Priority':<10} | {'Due Date':<12}")
            print("-" * 50)
        for task in completed_task:
            print(f"{task['name']:<20} | {task['priority']:<10} | {task['due_date']:<12}")

    elif choice == "5":
        print("Exiting...")

    

              
        



 