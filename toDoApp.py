tasks = []

def addtask(task):
    tasks.append(task)
    print("Task added!")

def showTasks():
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")

def removetask(tasknumber):
    if len(tasks) == 0:
        print("No tasks to remove.")
    elif 1 <= tasknumber <= len(tasks):
        tasks.pop(tasknumber - 1)
        print("Task removed!")
    else:
        print("Invalid task number!")

def main():
    while True:
        print("\n1. Add Task")
        print("2. Show Tasks")
        print("3. Remove Task")
        print("4. Exit")
        ch = input("Enter choice : ")
        if ch == "1":
            t = input("Enter Task : ")
            addtask(t)
        elif ch == "2":
            showTasks()
        elif ch == "3":
            n = int(input("Enter Task number to remove: "))
            removetask(n)   
        elif ch == "4":
            break;
        else:
            print("wrong choice!!")
main()
