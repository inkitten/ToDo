tasks = {}

def add_group():
    group_name = input("Group Name: ").strip().capitalize()

    if group_name in tasks:
        print("Group already exists")
        return

    tasks[group_name] = []


def add_tasks():
    task_title = input("Title: ")
    task_group = input("Group: ").strip().capitalize()

    if task_group not in tasks:
        print("Not a valid group name")
        return

    if any(task["title"] == task_title for task in tasks[task_group]):
        print("Task already exists")
        return

    tasks[task_group].append({
        "title": task_title,
        "group": task_group,
        "completed": False
    })

def task_log():
    for key in tasks.keys():
        print(f"{key}:\n")

        if not tasks[group]:
            print("\tNo tasks\n")
            continue

        for idx, item in enumerate(tasks[key]):
            status = "✓" if item["completed"] else "✗"
            print(f"\t{idx + 1}. {item['title']} [{status}]")



def complete_task():
    task_group = input("Group: ").strip().capitalize()

    if task_group not in tasks:
        print("Group not found")
        return

    for idx, task in enumerate(tasks[task_group]):
        print(f"{idx + 1}. {task['title']}")

    try:
        task_num = int(input("Task number: "))
    except ValueError:
        print("Invalid number")
        return

    if task_num < 1 or task_num > len(tasks[task_group]):
        print("Invalid task number")
        return

    tasks[task_group][task_num - 1]["completed"] = True
    print("Task completed!")


def main():
    print("\tWelcome to ToDo app")
    print("#"*30)
    while True:
        print("Choose an option: ")
        print("1. New Group")
        print("2. New Task")
        print("3. Log")
        print("4. Complete tasks")
        print("5. Exit")
        try:
            choise = int(input("> ").strip())
        except ValueError:
            print("Not a valid option")
            continue
        if choise not in range(1, 6):
            print("Not a valid option")
            continue
        elif choise == 1:
            add_group()
        elif choise == 2:
            add_tasks()
        elif choise == 3:
            task_log()
        elif choise == 4:
            complete_task()
        elif choise == 5:
            print("Goodby")
            break


if __name__ == "__main__":
    main()