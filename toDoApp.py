# toDoApp.py

tasks = []

def addtask(task):
    tasks.append(task)
    print("Task added!")

def showTasks():
    if len(tasks) == 0:
        print("No tasks yet")
    else:
        for i in range(len(tasks)):
            print(i+1, ".", tasks[i])

def removetask(tasknumber):
    if 1 <= tasknumber <= len(tasks):
        tasks.pop(tasknumber - 1)  # fix index
        print("Task removed!!")
    else:
        print("Invalid task number!")

def main():
    while True:
        print("\n=== To-Do App ===")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Remove Task")
        print("4. Exit")
        ch = input("Enter choice: ")
        if ch == "1":
            t = input("Enter task: ")
            addtask(t)
        elif ch == "2":
            showTasks()
        elif ch == "3":
            n = int(input("Enter task no to remove: "))
            removetask(n)
        elif ch == "4":
            print("Goodbye!")
            break
        else:
            print("Wrong choice!!")

main()
